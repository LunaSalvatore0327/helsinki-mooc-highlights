# University of Helsinki MOOC Highlights

Selected programming exercises from the University of Helsinki’s open online courses (MOOC) in Python and Haskell (2026). To respect academic integrity, this repository includes only a curated sample of exercises rather than complete course solutions.

## Coursework Summary

| Course | Language | Credits | Status | Grade |
| :--- | :--- | :---: | :--- | :---: |
| Introduction to Programming | Python | 5 ECTS | Completed | 5/5 |
| Advanced Course in Programming | Python | 5 ECTS | Coursework and final exam completed (grade and credit registration pending) | Pending |
| Functional Programming I | Haskell | 5 ECTS | Completed | 5/5 |
| Functional Programming II | Haskell | 5 ECTS | Completed | 5/5 |

**Total:** 15 ECTS awarded (5/5 in all three completed courses); 5 ECTS pending.

## Included Highlights

### Python (`python/`)
* **`spellchecker.py`**: Reads a vocabulary file, matches words case-insensitively, flags unknown words and suggests close alternatives using `difflib`.
* **`most_common_words.py`**: Reads text files, normalises punctuation and computes word-frequency counts above a specified threshold.
* **`balance_brackets.py`**: Validates nested bracket matching using stack-like string and delimiter checks.

### Haskell (`haskell/`)
* **Lecture 16 — QuickCheck Property-Based Testing (Character Frequency)**: Defines QuickCheck properties for character-frequency counters, checking total counts, frequency positivity, alphabetic-character totals and output ordering.

## Notes
* Course descriptions and syllabi are published by the Department of Computer Science, University of Helsinki.
* Related project: [`zh-en-mt-eval-mini`](https://github.com/LunaSalvatore0327/zh-en-mt-eval-mini) — sentence- and corpus-level BLEU/chrF evaluation for 13 constructed Chinese-to-English diagnostic examples using Python and `sacrebleu`.
