cd "/voc/work/Demo/MP2Test/W9_Mini Project & Rubric/learner"
source .venv/bin/activate
source .env

## notes:-

 # please note that i have removed API keys from the .env file and reflection.md file after use 
 # I am submitting all the three files  mp2_rag.py, mp2_reflection.md, and data/learner_questions.jsonl.
 # Also , submitting the zip file 

## steps followed 
pip install openai qdrant-client


export OPENAI_API_KEY="your-new-openai-key"
export QDRANT_URL="https://e4a78df6-5334-4c3a-a743-2013e7e30a69.eu-west-2-0.aws.cloud.qdrant.io:6333"
export QDRANT_API_KEY="your-new-qdrant-key"

pip install openai qdrant-client

pip install python-dotenv

--cd "/voc/work/Demo/MP2Test/W9_Mini Project & Rubric/learner"
--source .venv/bin/activate
--source .env
--python mp2_rag.py ingest

source .env
python mp2_rag.py ingest
python mp2_rag.py ask
python mp2_rag.py validate



## My execution steps :Ran in bash terminal.

labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ pip install openai qdrant-client
Defaulting to user installation because normal site-packages is not writeable
Requirement already satisfied: openai in /usr/local/lib/python3.10/dist-packages (2.31.0)
Requirement already satisfied: qdrant-client in /voc/work/.local/lib/python3.10/site-packages (1.20.0)
Requirement already satisfied: anyio<5,>=3.5.0 in /usr/local/lib/python3.10/dist-packages (from openai) (4.10.0)
Requirement already satisfied: distro<2,>=1.7.0 in /usr/local/lib/python3.10/dist-packages (from openai) (1.9.0)
Requirement already satisfied: httpx<1,>=0.23.0 in /usr/local/lib/python3.10/dist-packages (from openai) (0.28.1)
Requirement already satisfied: jiter<1,>=0.10.0 in /usr/local/lib/python3.10/dist-packages (from openai) (0.10.0)
Requirement already satisfied: pydantic<3,>=1.9.0 in /usr/local/lib/python3.10/dist-packages (from openai) (2.12.5)
Requirement already satisfied: sniffio in /usr/local/lib/python3.10/dist-packages (from openai) (1.3.0)
Requirement already satisfied: tqdm>4 in /usr/local/lib/python3.10/dist-packages (from openai) (4.67.3)
Requirement already satisfied: typing-extensions<5,>=4.11 in /usr/local/lib/python3.10/dist-packages (from openai) (4.15.0)
Requirement already satisfied: exceptiongroup>=1.0.2 in /usr/local/lib/python3.10/dist-packages (from anyio<5,>=3.5.0->openai) (1.3.0)
Requirement already satisfied: idna>=2.8 in /usr/lib/python3/dist-packages (from anyio<5,>=3.5.0->openai) (2.8)
Requirement already satisfied: certifi in /usr/lib/python3/dist-packages (from httpx<1,>=0.23.0->openai) (2019.11.28)
Requirement already satisfied: httpcore==1.* in /usr/local/lib/python3.10/dist-packages (from httpx<1,>=0.23.0->openai) (1.0.2)
Requirement already satisfied: h11<0.15,>=0.13 in /usr/local/lib/python3.10/dist-packages (from httpcore==1.*->httpx<1,>=0.23.0->openai) (0.14.0)
Requirement already satisfied: annotated-types>=0.6.0 in /usr/local/lib/python3.10/dist-packages (from pydantic<3,>=1.9.0->openai) (0.7.0)
Requirement already satisfied: pydantic-core==2.41.5 in /usr/local/lib/python3.10/dist-packages (from pydantic<3,>=1.9.0->openai) (2.41.5)
Requirement already satisfied: typing-inspection>=0.4.2 in /usr/local/lib/python3.10/dist-packages (from pydantic<3,>=1.9.0->openai) (0.4.2)
Requirement already satisfied: grpcio>=1.41.0 in /usr/local/lib/python3.10/dist-packages (from qdrant-client) (1.54.0)
Requirement already satisfied: numpy<2.3.0,>=1.21 in /usr/local/lib/python3.10/dist-packages (from qdrant-client) (1.26.4)
Requirement already satisfied: portalocker<5.0,>=2.7.0 in /usr/local/lib/python3.10/dist-packages (from qdrant-client) (2.7.0)
Requirement already satisfied: protobuf>=3.20.0 in /usr/local/lib/python3.10/dist-packages (from qdrant-client) (6.32.0)
Requirement already satisfied: urllib3<3,>=1.26.14 in /voc/work/.local/lib/python3.10/site-packages (from qdrant-client) (2.8.0)
Requirement already satisfied: h2<5,>=3 in /voc/work/.local/lib/python3.10/site-packages (from httpx[http2]>=0.20.0->qdrant-client) (4.4.1)
Requirement already satisfied: hyperframe<7,>=6.1 in /voc/work/.local/lib/python3.10/site-packages (from h2<5,>=3->httpx[http2]>=0.20.0->qdrant-client) (6.1.0)
Requirement already satisfied: hpack<5,>=4.2 in /voc/work/.local/lib/python3.10/site-packages (from h2<5,>=3->httpx[http2]>=0.20.0->qdrant-client) (4.2.0)
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ export OPENAI_API_KEY="voc-bmOCT55yk6lcwlJ1F5uFDXzzEjO3JgVcLk29SSwi4DnCer"
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ export QDRANT_URL="https://e4a78df6-5334-4c3a-a743-2013e7e30a69.eu-west-2-0.aws.cloud.qdrant.io:6333"
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ export QDRANT_API_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIiwic3ViamVjdCI6ImFwaS1rZXk6NjI2NGNmZDEtZTFkNC00YTg1LWFjMWMtZmQ3MWFkMGM3NzQ3In0.ARmyMb0nn4vQij66bItF3PnqwMttu726oIdldsK0ZEY"
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ pip install python-dotenv
Defaulting to user installation because normal site-packages is not writeable
Requirement already satisfied: python-dotenv in /usr/local/lib/python3.10/dist-packages (1.0.1)
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ source .env
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ python mp2_rag.py ingest
→ Loading corpus…
  5 documents loaded
→ Chunking…
  01_red_headed_league.txt: 14 chunks
  02_speckled_band.txt: 16 chunks
  03_blue_carbuncle.txt: 15 chunks
  04_engineers_thumb.txt: 18 chunks
  05_scandal_in_bohemia.txt: 21 chunks
→ Total chunks: 84
→ Setting up Qdrant collection…
→ Ingesting…
  Upserted 84 points

✓ Done. Try: python mp2_rag.py ask
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ python mp2_rag.py ask
Mini-RAG over the Sherlock Holmes corpus.
Type your question. Empty line or Ctrl-C to exit.

? "Why was Jabez Wilson paid to copy the encyclopedia?"

Jabez Wilson was paid to copy the encyclopedia as part of a scheme devised by John Clay, who calculated that the cost of paying Wilson was a small price for gaining unimpeded access to a significant amount of money in the bank vault. Wilson received a total of thirty-two pounds for his work, which was intended to distract him while Clay executed his plan. (Source: The Red-Headed League — The Capture)

  Sources:
    - The Red-Headed League — The Strange Work
    - The Red-Headed League — The Red-Headed League
    - The Red-Headed League — The Capture
  Latency: 3285ms

? What was hidden inside the goose in the blue carbuncle story 

Inside the goose in "The Adventure of the Blue Carbuncle," a brilliant blue gemstone was found, which was identified as the Blue Carbuncle of the Countess of Morcar. This gem had been stolen five days earlier from the Countess's bedroom at the Hotel Cosmopolitan. (Source: The Adventure of the Blue Carbuncle — The Carbuncle)

  Sources:
    - The Adventure of the Blue Carbuncle — The Carbuncle
    - The Adventure of the Blue Carbuncle — The Theft at the Cosmopolitan
    - The Adventure of the Blue Carbuncle — Tracing Henry Baker
  Latency: 2275ms

? 
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ python mp2_rag.py validate

  Validating 2 questions from predefined_questions.jsonl…

  ✓ q1_red_headed_league_assistant
      Q: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
      Cited: 01_red_headed_league.txt
      Expected: 01_red_headed_league.txt
      Facts matched: 1/5
      Latency: 3908ms

  ✓ q2_speckled_band_murder_weapon
      Q: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
      Cited: 02_speckled_band.txt
      Expected: 02_speckled_band.txt
      Facts matched: 4/6
      Latency: 2643ms

  Source-match: 2/2

labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ python mp2_rag.py validate

  Validating 3 questions from learner_questions.jsonl…

  ✓ q3_blue_carbuncle_stone
      Q: How did the blue carbuncle end up inside a goose, and why did Henry Baker get the wrong goose?
      Cited: 03_blue_carbuncle.txt
      Expected: 03_blue_carbuncle.txt
      Facts matched: 1/4
      Latency: 3660ms

  ✓ q4_engineers_thumb_press
      Q: What was the hydraulic press really used for, and how did Hatherley realise it was not used for fuller's earth?
      Cited: 04_engineers_thumb.txt
      Expected: 04_engineers_thumb.txt
      Facts matched: 2/4
      Latency: 2873ms

  ✓ q5_scandal_adler_marriage
      Q: How did Holmes become involved in Irene Adler's wedding, and how did that marriage help her escape him?
      Cited: 05_scandal_in_bohemia.txt
      Expected: 05_scandal_in_bohemia.txt
      Facts matched: 1/5
      Latency: 2158ms

  Source-match: 3/3

  Validating 2 questions from predefined_questions.jsonl…

  ✓ q1_red_headed_league_assistant
      Q: Who was the assistant working at Jabez Wilson's pawnshop, and what was his real identity?
      Cited: 01_red_headed_league.txt
      Expected: 01_red_headed_league.txt
      Facts matched: 1/5
      Latency: 2863ms

  ✓ q2_speckled_band_murder_weapon
      Q: What killed Julia Stoner at Stoke Moran, and how was the method discovered?
      Cited: 02_speckled_band.txt
      Expected: 02_speckled_band.txt
      Facts matched: 4/6
      Latency: 2659ms

  Source-match: 2/2
labsuser@vscode:~/Demo/MP2Test/W9_Mini Project & Rubric/learner$ 


## Analysis Results

## What worked

Retrieval found the right story every time. Source-match was 5/5 (3/3 on your learner questions, 2/2 on the predefined ones), and the Blue Carbuncle, Engineer's Thumb and Scandal in Bohemia questions each cited the story they came from.

## What didn't work

Answers were incomplete on the multi-hop question. For "What was hidden inside the goose," the answer named the gem and its theft from the Countess's room, but not how it got into the goose. The Ryder confession, which explains that, was not among the three sources in your ask run, so the model couldn't include it. Fact matching was also low: 9 of 24 expected facts matched overall (4 of 13 on learner questions).

## What I'd change

Check each expected_facts entry against the story text,  then rerun with k=5 for the multi-hop question.

## One surprise

Source-match was perfect while fact scores were under 40%. Retrieval found the right story every time, so the gap is in answer completeness or in my fact wording, not in finding the right chunk.

second validate run still printed both question sets. Only five questions were tested, so treat these numbers as a rough check.
