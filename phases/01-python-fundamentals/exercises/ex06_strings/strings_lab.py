"""Exercise 06: Strings & Text.

Run:
    uv run python tools/course.py check 01 ex06_strings
"""

from __future__ import annotations

import re


def build_csv_line(values: list[str]) -> str:
    """Join `values` into a single comma-separated string.

    build_csv_line(["a", "b", "c"]) -> "a,b,c"

    Use "".join / ",".join -- not string concatenation in a loop.
    """
    raise NotImplementedError


def normalize_whitespace(text: str) -> str:
    """Collapse any run of whitespace (spaces, tabs, newlines) into a
    single space, and strip leading/trailing whitespace.

    normalize_whitespace("  too   much\\n\\twhitespace  ") -> "too much whitespace"

    Use re.sub(r"\\s+", " ", text) plus .strip().
    """
    raise NotImplementedError


def is_palindrome(text: str) -> bool:
    """Return True if `text` is a palindrome, ignoring case, spaces, and
    punctuation.

    is_palindrome("A man, a plan, a canal: Panama") -> True
    is_palindrome("hello") -> False

    Hint: build a "cleaned" version keeping only alphanumeric characters,
    lowercased, then compare it to its reverse.
    """
    raise NotImplementedError


def extract_numbers(text: str) -> list[int]:
    """Extract every run of digits in `text` as an int, in order.

    extract_numbers("order #4521 has 3 items, total $125") -> [4521, 3, 125]

    Use re.findall(r"\\d+", text).
    """
    raise NotImplementedError


def title_case_preserving_acronyms(text: str, acronyms: set[str]) -> str:
    """Title-case every word in `text`, EXCEPT words that are already in
    `acronyms` (compared case-insensitively) -- those should be rendered
    in all uppercase, exactly as they'd appear in `acronyms` (uppercased).

    title_case_preserving_acronyms("the nasa budget report", {"nasa"})
      -> "The NASA Budget Report"
    """
    raise NotImplementedError
