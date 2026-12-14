"""Reference solution: Exercise 05 -- Comprehensions & Iteration."""

from __future__ import annotations

from collections.abc import Iterator


def squares_of_evens(n: int) -> list[int]:
    return [x * x for x in range(n) if x % 2 == 0]


def flatten(nested: list[list[int]]) -> list[int]:
    return [x for sub in nested for x in sub]


def invert_mapping(mapping: dict[str, int]) -> dict[int, str]:
    return {value: key for key, value in mapping.items()}


def first_n_squares_generator(n: int) -> Iterator[int]:
    return (x * x for x in range(n))


def pairwise_sums(numbers: list[int]) -> list[int]:
    return [a + b for a, b in zip(numbers, numbers[1:])]
