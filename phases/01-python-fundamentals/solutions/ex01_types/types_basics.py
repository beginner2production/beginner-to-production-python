"""Reference solution: Exercise 01 -- Syntax & Types."""

from __future__ import annotations


def swap(a: int, b: int) -> tuple[int, int]:
    return b, a


def safe_divide(numerator: float, denominator: float) -> float | None:
    if denominator == 0:
        return None
    return numerator / denominator


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(value, high))


def count_truthy(values: list[object]) -> int:
    return sum(1 for value in values if value)


def independent_copy(original: list[int]) -> list[int]:
    return original.copy()  # equivalently: list(original) or original[:]
