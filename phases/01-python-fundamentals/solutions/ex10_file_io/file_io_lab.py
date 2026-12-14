"""Reference solution: Exercise 10 -- File I/O & pathlib."""

from __future__ import annotations

import json
import string
from collections import Counter
from pathlib import Path
from typing import Any


def write_lines(path: Path, lines: list[str]) -> None:
    path.write_text("".join(f"{line}\n" for line in lines))


def read_lines(path: Path) -> list[str]:
    return path.read_text().splitlines()


def append_line(path: Path, line: str) -> None:
    with path.open("a") as f:
        f.write(f"{line}\n")


def save_json(path: Path, data: dict[str, Any]) -> None:
    path.write_text(json.dumps(data, indent=2))


def load_json(path: Path) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(path.read_text())
    return data


def count_words_in_file(path: Path) -> dict[str, int]:
    text = path.read_text()
    words = (word.strip(string.punctuation).lower() for word in text.split())
    return dict(Counter(word for word in words if word))
