# helsinki-mooc-highlights

Curated programming highlights from Computer Science coursework at the University of Helsinki Open University (15 ECTS completed; 5 ECTS in progress), selected to showcase clean code structure, text processing, recursion, and property-based testing.

> **Academic Integrity Note:** In accordance with University of Helsinki MOOC guidelines, full exercise sets and complete course solutions are intentionally not published. This repository contains only a small selection of representative intermediate exercises, refactored with explanatory comments and testing notes.

## Coursework Overview (15 ECTS Completed, 5 ECTS In Progress)

| Course | Provider | Credits | Status | Key Topics |
|---|---|---:|---|---|
| Introduction to Programming (BSCS1001) | [University of Helsinki Python MOOC](https://programming-26.mooc.fi/) | 5 ECTS | Completed | Control flow, data structures, file I/O, debugging |
| Advanced Course in Programming (BSCS1002) | [University of Helsinki Python MOOC](https://programming-26.mooc.fi/) | 5 ECTS | In progress (exam: Dec 2026) | OOP, recursion, comprehensions, regex, generators |
| Functional Programming I & II | [University of Helsinki Haskell MOOC](https://haskell.mooc.fi/) | 5 + 5 ECTS | Completed | Algebraic data types, higher-order functions, monads, QuickCheck |

## Repository Structure

```text
helsinki-mooc-highlights/
├── python/
│   ├── balance_brackets.py      # Recursive bracket-matching validator
│   ├── most_common_words.py     # Text preprocessing & word-frequency counter
│   └── spellchecker.py          # Approximate string matching with difflib
├── haskell/
│   └── char_freq_quickcheck.hs  # Lecture 16 QuickCheck property tests for character frequency
└── README.md
```

## Selected Highlights

### Python (`python/`)

- **`balance_brackets.py`** — Implements recursive structural validation for nested brackets (`()` and `[]`), ignoring non-bracket characters. Demonstrates recursive problem decomposition relevant to syntactic parsing and tree-structured text.
- **`most_common_words.py`** — Reads plain-text input, strips punctuation, and computes word-frequency counts above a specified threshold. Demonstrates foundational corpus-processing and dictionary aggregation patterns.
- **`spellchecker.py`** — Checks user text against a wordlist and suggests close matches using Python's standard-library `difflib.get_close_matches`. Demonstrates approximate string matching and candidate ranking.

### Haskell (`haskell/`)

- **`char_freq_quickcheck.hs`** — Property-based tests (Lecture 16) using `Test.QuickCheck` to verify invariants of a character-frequency counting function (e.g., total character count preservation and non-negative frequencies across randomly generated strings).

## Running & Testing

### Python (3.9+, standard library only)

```bash
python3 python/balance_brackets.py
python3 python/most_common_words.py
python3 python/spellchecker.py
```

*(Note: `spellchecker.py` expects a wordlist file such as `wordlist.txt` in the working directory, or update the file path inside the script before running.)*

### Haskell (GHC + QuickCheck)

```bash
# Run QuickCheck properties interactively in GHCi
ghci haskell/char_freq_quickcheck.hs
```

Inside GHCi, run your QuickCheck property functions (e.g., `quickCheck prop_...`) to verify 100 generated test cases per property.
