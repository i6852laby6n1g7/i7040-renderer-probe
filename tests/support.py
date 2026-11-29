"""Shared fixtures for the probe service test-suite."""

SAMPLE_TEXT = "Hello hello WORLD. This is a tiny corpus!"

SMALL_CORPUS = [
    "the quick brown fox",
    "jumps over the lazy dog",
    "The Quick Brown Fox",
]


def normalize_word(word: str) -> str:
    """Lower-case *word* and strip surrounding punctuation."""
    return word.strip(".,!?;:\"'()[]{}").lower()


def rounded_average(values):
    """Return the mean of *values* rounded to two decimals."""
    if not values:
        return 0.0
    return round(sum(values) / len(values), 2)


def corpus_lines(corpus=SMALL_CORPUS):
    """Flatten *corpus* into the individual non-empty lines."""
    return [line for text in corpus for line in text.splitlines() if line.strip()]


def dash_tokens(text):
    """Split *text* into tokens after normalizing dash variants."""
    return [token for token in normalize_dashes(text).split() if token]
