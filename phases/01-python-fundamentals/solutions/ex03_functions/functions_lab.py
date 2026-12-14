"""Reference solution: Exercise 03 -- Functions."""

from __future__ import annotations

from collections.abc import Callable


def make_multiplier(factor: int) -> Callable[[int], int]:
    def multiplier(value: int) -> int:
        return value * factor

    return multiplier


def summarize(*numbers: float, round_to: int | None = None) -> float:
    total = sum(numbers)
    if round_to is not None:
        total = round(total, round_to)
    return total


def format_full_name(first: str, last: str, *, upper: bool = False) -> str:
    full = f"{first} {last}"
    return full.upper() if upper else full


def make_counter() -> Callable[[], int]:
    count = 0

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment
