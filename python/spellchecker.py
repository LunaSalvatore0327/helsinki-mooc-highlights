"""Simple spell checker using difflib approximate string matching.

Reads a wordlist from a file and checks user input word-by-word,
suggesting close matches via difflib.get_close_matches.
Representative exercise from the University of Helsinki Python MOOC.

Run:
    python spellchecker.py
    python spellchecker.py wordlist.txt
"""

from __future__ import annotations

import sys
from difflib import get_close_matches
from pathlib import Path


DEFAULT_WORDLIST = "wordlist.txt"
MAX_SUGGESTIONS = 3
CUTOFF = 0.7  # similarity ratio threshold (0.0–1.0)


def load_wordlist(path: str) -> set[str]:
    """Load valid words from *path*, one word per line."""
    p = Path(path)
    if not p.exists():
        print(f"Warning: wordlist '{path}' not found — spell checker "
              f"will flag all words as unknown.")
        return set()
    with p.open(encoding="utf-8") as f:
        return {line.strip().lower() for line in f if line.strip()}


def check_word(word: str, wordlist: set[str]) -> list[str]:
    """Return up to *MAX_SUGGESTIONS* close matches for *word* if unknown."""
    word = word.lower().strip(".,!?;:\"'()[]")
    if not word or word in wordlist:
        return []
    return get_close_matches(word, sorted(wordlist), n=MAX_SUGGESTIONS, cutoff=CUTOFF)


def main() -> None:
    wordlist_path = sys.argv[1] if len(sys.argv) >= 2 else DEFAULT_WORDLIST
    wordlist = load_wordlist(wordlist_path)

    print(f"Spell Checker (wordlist: {wordlist_path}, "
          f"{len(wordlist)} words)")
    print("Type a word or sentence (empty line to quit):\n")

    while True:
        line = input("> ").strip()
        if not line:
            break

        words = line.split()
        for word in words:
            suggestions = check_word(word, wordlist)
            clean = word.lower().strip(".,!?;:\"'()[]")
            if suggestions:
                print(f"  '{word}' → did you mean: {', '.join(suggestions)}?")
            elif clean and clean not in wordlist:
                print(f"  '{word}' → no suggestions found")


if __name__ == "__main__":
    main()
