"""Recursive bracket-matching validator.

Checks whether brackets `()` and `[]` are correctly nested and balanced
in a string, ignoring all non-bracket characters. This is a representative
exercise from the University of Helsinki Python MOOC (Advanced Course).

Run:
    python balance_brackets.py
"""

from __future__ import annotations


def is_balanced(text: str) -> bool:
    """Return True if all brackets in *text* are correctly nested.

    Uses a recursive helper that processes the string left to right,
    matching each closing bracket against the most recent unmatched
    opening bracket.
    """
    return _check(text, 0, [])


def _check(text: str, index: int, stack: list[str]) -> bool:
    """Recursive helper: traverse *text* from *index*, tracking openers."""
    # Base case: reached end of string — balanced only if no openers remain
    if index == len(text):
        return len(stack) == 0

    char = text[index]

    if char in "([":                       # opening bracket → push onto stack
        return _check(text, index + 1, stack + [char])
    elif char == ")":                      # must match most recent '('
        return bool(stack) and stack[-1] == "(" and _check(text, index + 1, stack[:-1])
    elif char == "]":                      # must match most recent '['
        return bool(stack) and stack[-1] == "[" and _check(text, index + 1, stack[:-1])
    else:                                  # non-bracket character → skip
        return _check(text, index + 1, stack)


# ── Demo / manual tests ──────────────────────────────────────────────
if __name__ == "__main__":
    test_cases = [
        ("()", True),
        ("([])", True),
        ("([()])", True),
        ("(", False),
        (")](", False),
        ("([)]", False),
        ("a(b[c]d)e", True),               # non-bracket characters ignored
        ("", True),                        # empty string is trivially balanced
        ("no brackets here", True),
    ]

    all_passed = True
    for text, expected in test_cases:
        result = is_balanced(text)
        status = "PASS" if result == expected else "FAIL"
        if result != expected:
            all_passed = False
        print(f"[{status}] is_balanced({text!r}) = {result}  (expected {expected})")

    print(f"\n{'All tests passed.' if all_passed else 'Some tests FAILED.'}")
