# test.py
# Basic tests using Python's built-in unittest module (no installs needed).

import unittest


def multiply(a, b):
    return a * b


def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


class TestBasics(unittest.TestCase):

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_palindrome_true(self):
        self.assertTrue(is_palindrome("Race car"))

    def test_palindrome_false(self):
        self.assertFalse(is_palindrome("hello"))


if __name__ == "__main__":
    unittest.main()
