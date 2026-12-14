"""Reference solution: Exercise 04 -- Collections."""

from __future__ import annotations

from collections import Counter, defaultdict, deque


def dedupe_preserve_order(items: list[int]) -> list[int]:
    seen: set[int] = set()
    result: list[int] = []
    for item in items:
        if item in seen:
            continue
        seen.add(item)
        result.append(item)
    return result


def group_by_parity(numbers: list[int]) -> dict[str, list[int]]:
    groups: dict[str, list[int]] = defaultdict(list)
    for number in numbers:
        key = "even" if number % 2 == 0 else "odd"
        groups[key].append(number)
    return dict(groups)


def most_common_word(words: list[str]) -> str:
    counts: Counter[str] = Counter()
    first_seen_original: dict[str, str] = {}
    first_seen_index: dict[str, int] = {}

    for index, word in enumerate(words):
        key = word.lower()
        counts[key] += 1
        if key not in first_seen_original:
            first_seen_original[key] = word
            first_seen_index[key] = index

    best_key = min(counts, key=lambda k: (-counts[k], first_seen_index[k]))
    return first_seen_original[best_key]


def rotate_left(items: list[int], steps: int) -> list[int]:
    rotated = deque(items)
    rotated.rotate(-steps)
    return list(rotated)
