"""Exercise 01: Syntax & Types.

Implement each function below. Don't change the signatures -- the tests
import these exact names. Run:

    uv run python tools/course.py check 01 ex01_types

Note: the signatures already have type hints (`-> int`, etc). You don't
need to know the full rules behind them yet -- that's Phase 02 -- just
treat them as a note of what each function takes/returns.
"""

from __future__ import annotations


def swap(a: int, b: int) -> tuple[int, int]:
    """Return (b, a) -- i.e. the two values swapped, as a tuple.

    Do this with tuple unpacking, not a temp variable.
    """
    raise NotImplementedError


def safe_divide(numerator: float, denominator: float) -> float | None:
    """Return numerator / denominator, or None if denominator is 0.

    Must not raise ZeroDivisionError.
    """
    raise NotImplementedError


def clamp(value: float, low: float, high: float) -> float:
    """Return value, restricted to the inclusive range [low, high].

    clamp(15, 0, 10) -> 10
    clamp(-5, 0, 10) -> 0
    clamp(5, 0, 10)  -> 5
    """
    raise NotImplementedError


def count_truthy(values: list[object]) -> int:
    """Return how many items in `values` are truthy.

    Remember: 0, 0.0, "", [], {}, set(), None, and False are all falsy.
    Everything else is truthy.
    """
    raise NotImplementedError


def independent_copy(original: list[int]) -> list[int]:
    """Return a NEW list with the same contents as `original`.

    Mutating the returned list must NOT affect `original`.
    """
    raise NotImplementedError
