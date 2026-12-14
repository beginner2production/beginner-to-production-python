"""Exercise 05: Comprehensions & Iteration.

Run:
    uv run python tools/course.py check 01 ex05_comprehensions

Use an actual comprehension/generator expression for each function below
(that's the point of the exercise) -- not a manual for-loop with .append.
"""

from __future__ import annotations

from collections.abc import Iterator


def squares_of_evens(n: int) -> list[int]:
    """Return [x*x for each even x in range(n)].

    squares_of_evens(10) -> [0, 4, 16, 36, 64]
    """
    raise NotImplementedError


def flatten(nested: list[list[int]]) -> list[int]:
    """Flatten a list of lists into a single list, preserving order.

    flatten([[1, 2], [3], [], [4, 5]]) -> [1, 2, 3, 4, 5]

    Use a nested comprehension: [x for sub in nested for x in sub]
    """
    raise NotImplementedError


def invert_mapping(mapping: dict[str, int]) -> dict[int, str]:
    """Swap keys and values.

    invert_mapping({"a": 1, "b": 2}) -> {1: "a", 2: "b"}

    Use a dict comprehension. You may assume values are unique.
    """
    raise NotImplementedError


def first_n_squares_generator(n: int) -> Iterator[int]:
    """Return a GENERATOR (not a list) yielding 0*0, 1*1, 2*2, ... for the
    first n non-negative integers.

    Use a generator expression: (x*x for x in range(n))
    The test checks that the return value is lazy (a generator), not a
    fully materialized list.
    """
    raise NotImplementedError


def pairwise_sums(numbers: list[int]) -> list[int]:
    """Return the sum of each adjacent pair.

    pairwise_sums([1, 2, 3, 4]) -> [3, 5, 7]   # 1+2, 2+3, 3+4
    pairwise_sums([5]) -> []                     # no pairs possible

    Use zip(numbers, numbers[1:]) inside a comprehension.
    """
    raise NotImplementedError
