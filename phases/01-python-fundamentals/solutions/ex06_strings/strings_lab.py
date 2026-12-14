"""Reference solution: Exercise 06 -- Strings & Text."""

from __future__ import annotations

import re


def build_csv_line(values: list[str]) -> str:
    return ",".join(values)


def normalize_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def is_palindrome(text: str) -> bool:
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def extract_numbers(text: str) -> list[int]:
    return [int(match) for match in re.findall(r"\d+", text)]


def title_case_preserving_acronyms(text: str, acronyms: set[str]) -> str:
    lowered_acronyms = {acronym.lower() for acronym in acronyms}
    words = text.split()
    result_words = [
        word.upper() if word.lower() in lowered_acronyms else word.title() for word in words
    ]
    return " ".join(result_words)
