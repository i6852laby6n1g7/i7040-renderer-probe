import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tests.support import SAMPLE_TEXT, SMALL_CORPUS, normalize_word
from src.textstats import STRIP_CHARS, average_word_length, normalize_word as library_normalize, unique_words, word_count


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

    def test_shared_normalization_matches_library(self):
        for token in ["\u00abbonjour\u00bb", "\u2018bonjour\u2019", "Hello,", "WORLD.", "plain"]:
            self.assertEqual(normalize_word(token), library_normalize(token))

    def test_strip_chars_is_ascii_superset(self):
        self.assertIn(".", STRIP_CHARS)
        self.assertEqual(unique_words("\u2018bonjour\u2019 bonjour"), 1)

    def test_typographic_quotation_marks(self):
        self.assertEqual(unique_words("\u00abbonjour\u00bb \u201cbonjour\u201d bonjour"), 1)


class TestAverageWordLength(unittest.TestCase):
    def test_known_values(self):
        self.assertAlmostEqual(average_word_length("ab cde"), 2.5)

    def test_empty_input(self):
        self.assertEqual(average_word_length(""), 0.0)

    def test_sample_text_positive(self):
        self.assertGreater(average_word_length(SAMPLE_TEXT), 0.0)


if __name__ == "__main__":
    unittest.main()
