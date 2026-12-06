# helsinki-mooc-highlights

Curated programming highlights from Computer Science coursework at the University of Helsinki Open University (15 ECTS awarded; 5 ECTS in progress), selected to showcase clean code structure, text processing, recursion, and property-based testing.

> **Academic Integrity Note:** In accordance with University of Helsinki MOOC guidelines, full exercise sets and complete course solutions are intentionally not published. This repository contains only a small selection of representative intermediate exercises, refactored with explanatory comments and testing notes.

## Coursework Overview (15 ECTS Awarded, 5 ECTS In Progress)

| Course | Provider | Credits | Status | Key Topics |
|---|---|---:|---|---|
| Introduction to Programming (BSCS1001) | [University of Helsinki Python MOOC](https://programming-26.mooc.fi/) | 5 ECTS | Completed (5/5) | Control flow, data structures, file I/O, debugging |
| Advanced Course in Programming (BSCS1002) | [University of Helsinki Python MOOC](https://programming-26.mooc.fi/) | 5 ECTS | In progress (exam: 15 Dec 2026) | OOP, recursion, comprehensions, regex, generators |
| Functional Programming I & II | [University of Helsinki Haskell MOOC](https://haskell.mooc.fi/) | 5 + 5 ECTS | Completed (5/5 in both) | Algebraic data types, higher-order functions, monads, QuickCheck |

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
