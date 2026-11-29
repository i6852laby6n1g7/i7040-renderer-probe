"""Small text-statistics helpers."""


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in *text*."""
    return len(text.split())


def unique_words(text: str) -> int:
    """Return the number of distinct words, ignoring case and punctuation."""
    seen = set()
    for word in text.split():
        cleaned = word.strip(".,!?;:\"'()[]{}").lower()
        if cleaned:
            seen.add(cleaned)
    return len(seen)


def average_word_length(text: str) -> float:
    """Return the mean word length in characters, or 0.0 for empty input."""
    words = text.split()
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words)
