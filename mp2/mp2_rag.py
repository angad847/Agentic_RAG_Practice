from __future__ import annotations

import json
import os
import re
import sys
import time
import uuid
from pathlib import Path
from typing import Any

#!pip install python-dotenv
from openai import OpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

# ─── Configuration ──────────────────────────────────────────────────────

CORPUS_DIR        = Path(__file__).parent / "corpus"
DATA_DIR          = Path(__file__).parent / "data"
COLLECTION_NAME   = "mp2_sherlock"
EMBEDDING_MODEL   = "text-embedding-3-small"
EMBEDDING_DIM     = 1536
CHAT_MODEL        = "gpt-4o-mini"
TARGET_CHUNK_SIZE = 500   # characters
CHUNK_OVERLAP     = 80    # characters

openai = OpenAI()
qdrant = QdrantClient(
    url=os.environ["QDRANT_URL"],
    api_key=os.environ.get("QDRANT_API_KEY"),
)
# ─── Step 1 ───
def load_corpus(corpus_dir: Path) -> list[dict[str, Any]]:
    docs = []
    for path in sorted(corpus_dir.glob("*.txt")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        title = next((ln.strip() for ln in text.splitlines() if ln.strip()), path.stem)
        docs.append({"source": path.name, "title": title, "text": text})
    return docs


# ─── Step 2 ───
def _is_header(line: str) -> bool:
    line = line.strip()
    return 0 < len(line) < 60 and not line.endswith((".", ",", ";", ":", "!", "?", '"', "”"))


def chunk_document(doc: dict[str, Any]) -> list[dict[str, Any]]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", doc["text"]) if p.strip()]
    chunks: list[dict[str, Any]] = []
    section = "Introduction"
    buffer = ""

    def flush():
        nonlocal buffer
        if buffer.strip():
            chunks.append({
                "source": doc["source"],
                "title": doc["title"],
                "section": section,
                "text": buffer.strip(),
            })
        # keep a small overlap for context continuity
        buffer = buffer[-CHUNK_OVERLAP:] if buffer else ""

    for para in paragraphs:
        if _is_header(para) and "\n" not in para:
            flush()
            buffer = ""          # no overlap across sections
            section = para
            continue
        # split very long paragraphs into windows
        while len(para) > TARGET_CHUNK_SIZE:
            if buffer and len(buffer) + len(para) > TARGET_CHUNK_SIZE:
                flush()
            take = TARGET_CHUNK_SIZE - len(buffer)
            buffer += " " + para[:take]
            para = para[take:]
            flush()
        if len(buffer) + len(para) + 1 > TARGET_CHUNK_SIZE:
            flush()
        buffer += ("\n" if buffer else "") + para
    if buffer.strip():
        chunks.append({"source": doc["source"], "title": doc["title"],
                       "section": section, "text": buffer.strip()})
    return chunks


# ─── Step 3 ───
def embed_texts(texts: list[str]) -> list[list[float]]:
    vectors: list[list[float]] = []
    for i in range(0, len(texts), 64):
        batch = texts[i:i + 64]
        resp = openai.embeddings.create(model=EMBEDDING_MODEL, input=batch)
        vectors.extend(d.embedding for d in resp.data)
    return vectors


# ─── Step 4 ───
def setup_collection() -> None:
    if qdrant.collection_exists(COLLECTION_NAME):
        qdrant.delete_collection(COLLECTION_NAME)
    qdrant.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=EMBEDDING_DIM, distance=Distance.COSINE),
    )


# ─── Step 5 ───
def ingest_chunks(chunks: list[dict[str, Any]]) -> None:
    vectors = embed_texts([c["text"] for c in chunks])
    points = [
        PointStruct(id=str(uuid.uuid4()), vector=vec, payload=chunk)
        for chunk, vec in zip(chunks, vectors)
    ]
    for i in range(0, len(points), 100):
        qdrant.upsert(collection_name=COLLECTION_NAME, points=points[i:i + 100])
    print(f"  Upserted {len(points)} points")


# ─── Step 6 ───
def retrieve(query: str, k: int = 3) -> list[dict[str, Any]]:
    qvec = embed_texts([query])[0]
    res = qdrant.query_points(
        collection_name=COLLECTION_NAME, query=qvec, limit=k, with_payload=True
    )
    return [{**p.payload, "score": p.score} for p in res.points]


# ─── Step 7 ───

SYSTEM_PROMPT = """You are a helpful assistant answering questions about a small
collection of Sherlock Holmes stories. You will be given the user's question and
several relevant excerpts. Use ONLY the provided excerpts to answer. If the
excerpts don't contain the answer, say so plainly. Cite the source (story title
+ section) in your answer."""

def answer(question: str, k: int = 3) -> dict[str, Any]:
    start = time.time()
    hits = retrieve(question, k=k)
    context = "\n\n".join(
        f"[Source: {h['title']} — {h['section']}]\n{h['text']}" for h in hits
    )
    resp = openai.chat.completions.create(
        model=CHAT_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Question: {question}\n\nExcerpts:\n{context}"},
        ],
    )
    return {
        "question": question,
        "answer": resp.choices[0].message.content,
        "citations": [
            {"source": h["source"], "title": h["title"],
             "section": h["section"], "score": h["score"]}
            for h in hits
        ],
        "latency_ms": int((time.time() - start) * 1000),
    }

# ─── Validation harness (provided — do not modify) ──────────────────────

def validate_against(jsonl_path: Path) -> None:
    questions = [json.loads(line) for line in jsonl_path.read_text().splitlines() if line.strip()]
    print(f"\n  Validating {len(questions)} questions from {jsonl_path.name}…\n")

    hits = 0
    for q in questions:
        result = answer(q["question"], k=3)
        cited_sources = {cit["source"] for cit in result["citations"]}
        source_hit = q["expected_source"] in cited_sources

        ans_lower = result["answer"].lower()
        facts_hit = sum(1 for fact in q.get("expected_facts", []) if fact.lower() in ans_lower)
        facts_total = len(q.get("expected_facts", []))

        verdict = "✓" if source_hit else "✗"
        print(f"  {verdict} {q['id']}")
        print(f"      Q: {q['question']}")
        print(f"      Cited: {', '.join(cited_sources)}")
        print(f"      Expected: {q['expected_source']}")
        print(f"      Facts matched: {facts_hit}/{facts_total}")
        print(f"      Latency: {result.get('latency_ms', '?')}ms")
        print()
        if source_hit:
            hits += 1

    print(f"  Source-match: {hits}/{len(questions)}")


# ─── CLI (provided — do not modify) ─────────────────────────────────────

def cmd_ingest() -> None:
    print("→ Loading corpus…")
    docs = load_corpus(CORPUS_DIR)
    print(f"  {len(docs)} documents loaded")

    print("→ Chunking…")
    all_chunks: list[dict[str, Any]] = []
    for doc in docs:
        chunks = chunk_document(doc)
        all_chunks.extend(chunks)
        print(f"  {doc['source']}: {len(chunks)} chunks")

    print(f"→ Total chunks: {len(all_chunks)}")
    print("→ Setting up Qdrant collection…")
    setup_collection()

    print("→ Ingesting…")
    ingest_chunks(all_chunks)
    print("\n✓ Done. Try: python mp2_rag.py ask")


def cmd_ask() -> None:
    print("Mini-RAG over the Sherlock Holmes corpus.")
    print("Type your question. Empty line or Ctrl-C to exit.\n")
    while True:
        try:
            q = input("? ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if not q:
            return
        result = answer(q, k=3)
        print(f"\n{result['answer']}\n")
        print("  Sources:")
        for c in result["citations"]:
            print(f"    - {c['title']} — {c['section']}")
        print(f"  Latency: {result.get('latency_ms', '?')}ms\n")


def cmd_validate() -> None:
    validate_against(DATA_DIR / "learner_questions.jsonl") 
    learner_path = DATA_DIR / "predefined_questions.jsonl"
    if learner_path.exists():
        first = json.loads(learner_path.read_text().splitlines()[0])
        if not first["question"].startswith("Replace this"):
            validate_against(learner_path)


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    cmd = sys.argv[1]
    if cmd == "ingest":   cmd_ingest()
    elif cmd == "ask":    cmd_ask()
    elif cmd == "validate": cmd_validate()
    else:
        print(f"Unknown command: {cmd}\n")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
