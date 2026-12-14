"""Exercise 10: File I/O & pathlib.

Run:
    uv run python tools/course.py check 01 ex10_file_io

The tests use pytest's `tmp_path` fixture (a fresh temp directory per
test) -- you don't need to worry about cleaning anything up.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def write_lines(path: Path, lines: list[str]) -> None:
    """Write `lines` to `path`, one per line (each ending in "\\n").

    Use `with path.open("w") as f:` or `path.write_text(...)`.
    """
    raise NotImplementedError


def read_lines(path: Path) -> list[str]:
    """Read `path` and return its lines, WITHOUT trailing newlines."""
    raise NotImplementedError


def append_line(path: Path, line: str) -> None:
    """Append a single line (plus "\\n") to `path`. `path` may or may not
    already exist.
    """
    raise NotImplementedError


def save_json(path: Path, data: dict[str, Any]) -> None:
    """Write `data` to `path` as pretty-printed JSON (indent=2)."""
    raise NotImplementedError


def load_json(path: Path) -> dict[str, Any]:
    """Read and parse the JSON object stored at `path`."""
    raise NotImplementedError


def count_words_in_file(path: Path) -> dict[str, int]:
    """Read the text file at `path` and return a mapping of
    lowercased word -> occurrence count.

    "Words" are whitespace-separated tokens; strip surrounding punctuation
    with `word.strip(string.punctuation)` (import `string`) before
    counting, and skip anything that becomes empty after stripping.
    """
    raise NotImplementedError
