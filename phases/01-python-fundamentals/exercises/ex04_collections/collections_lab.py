"""Exercise 04: Collections.

Run:
    uv run python tools/course.py check 01 ex04_collections
"""

from __future__ import annotations


def dedupe_preserve_order(items: list[int]) -> list[int]:
    """Return `items` with duplicates removed, keeping the FIRST
    occurrence of each value and preserving original order.

    dedupe_preserve_order([1, 2, 1, 3, 2, 4]) -> [1, 2, 3, 4]

    Use a set to track what you've seen -- don't use `x in result_list`
    (that's O(n) per check, O(n^2) overall).
    """
    raise NotImplementedError


def group_by_parity(numbers: list[int]) -> dict[str, list[int]]:
    """Group numbers into {"even": [...], "odd": [...]}, preserving the
    relative order within each group.

    group_by_parity([1, 2, 3, 4, 5]) -> {"even": [2, 4], "odd": [1, 3, 5]}

    Use collections.defaultdict(list).
    """
    raise NotImplementedError


def most_common_word(words: list[str]) -> str:
    """Return the most frequently occurring word (case-insensitive).

    On a tie, return whichever of the tied words appears FIRST in the
    input list.

    most_common_word(["a", "b", "a", "c", "b", "a"]) -> "a"

    Use collections.Counter.
    """
    raise NotImplementedError


def rotate_left(items: list[int], steps: int) -> list[int]:
    """Return a NEW list with `items` rotated left by `steps` positions.

    rotate_left([1, 2, 3, 4, 5], 2) -> [3, 4, 5, 1, 2]
    rotate_left([1, 2, 3], 0) -> [1, 2, 3]

    `steps` may be larger than len(items) -- handle that (e.g. via modulo).
    Use collections.deque and its .rotate() method.
    """
    raise NotImplementedError
