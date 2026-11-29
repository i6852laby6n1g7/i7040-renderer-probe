import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.support import SAMPLE_TEXT, SMALL_CORPUS, dash_tokens, normalize_word
from src.textstats import average_word_length, unique_words, word_count


class TestWordCount(unittest.TestCase):
    def test_counts_words(self):
        self.assertEqual(word_count("hello world"), 2)
        self.assertEqual(word_count("  "), 0)
        self.assertEqual(word_count(SAMPLE_TEXT), 8)

    def test_counts_corpus(self):
        self.assertEqual(word_count("\n".join(SMALL_CORPUS)), 13)


class TestUniqueWords(unittest.TestCase):
    def test_ignores_case_and_punctuation(self):
        self.assertEqual(unique_words("Hello hello WORLD."), 2)

    def test_empty_input(self):
        self.assertEqual(unique_words(""), 0)

    def test_sample_text(self):
        self.assertEqual(unique_words(SAMPLE_TEXT), 7)

    def test_matches_normalized_tokens(self):
        tokens = {normalize_word(w) for w in SAMPLE_TEXT.split()}
        self.assertEqual(unique_words(SAMPLE_TEXT), len(tokens - {""}))


class TestNormalizeDashes(unittest.TestCase):
    def test_replaces_en_dash(self):
        self.assertEqual(normalize_dashes("a\u2013b"), "a-b")

    def test_replaces_em_dash_and_hyphen_kept(self):
        self.assertEqual(normalize_dashes("a\u2014b-c"), "a-b-c")

    def test_dash_tokens_helper(self):
        self.assertEqual(dash_tokens("one\u2013two three"), ["one-two", "three"])


class TestAverageWordLength(unittest.TestCase):
    def test_known_values(self):
        self.assertAlmostEqual(average_word_length("ab cde"), 2.5)

    def test_empty_input(self):
        self.assertEqual(average_word_length(""), 0.0)

    def test_sample_text_positive(self):
        self.assertGreater(average_word_length(SAMPLE_TEXT), 0.0)


if __name__ == "__main__":
    unittest.main()
