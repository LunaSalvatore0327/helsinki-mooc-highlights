"""Word-frequency counter with text preprocessing.

Reads plain-text input from a file (or stdin), strips punctuation,
folds to lowercase, and prints words whose frequency meets a threshold.
Representative exercise from the University of Helsinki Python MOOC.

Run:
    python most_common_words.py
    python most_common_words.py input.txt 5
"""

from __future__ import annotations

import sys
from collections import Counter
from string import punctuation


def preprocess(text: str) -> list[str]:
    """Lowercase, strip punctuation, and split *text* into word tokens."""
    cleaned = text.lower().strip()
    # Remove leading/trailing punctuation from each word token
    words = [w.strip(punctuation) for w in cleaned.split()]
    # Drop empty strings (e.g., tokens that were only punctuation)
    return [w for w in words if w]


def word_frequencies(text: str, threshold: int = 1) -> list[tuple[str, int]]:
    """Return words with frequency >= *threshold*, sorted by count desc."""
    freqs = Counter(preprocess(text))
    return [(word, count) for word, count in freqs.most_common()
            if count >= threshold]


def main() -> None:
    threshold = 1
    text = ""

    if len(sys.argv) >= 2:
        with open(sys.argv[1], encoding="utf-8") as f:
            text = f.read()
        if len(sys.argv) >= 3:
            threshold = int(sys.argv[2])
    else:
        print("Enter text (Ctrl+D / Ctrl+Z to finish):")
        text = sys.stdin.read()

    print(f"\nWords appearing >= {threshold} time(s):\n")
    for word, count in word_frequencies(text, threshold):
        print(f"{word:<20} {count}")

    total = len(preprocess(text))
    unique = len(set(preprocess(text)))
    print(f"\nTotal tokens: {total} | Unique: {unique}")


if __name__ == "__main__":
    main()
