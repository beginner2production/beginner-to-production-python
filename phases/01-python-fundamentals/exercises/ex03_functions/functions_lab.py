"""Exercise 03: Functions.

Run:
    uv run python tools/course.py check 01 ex03_functions
"""

from __future__ import annotations

from collections.abc import Callable


def make_multiplier(factor: int) -> Callable[[int], int]:
    """Return a function that multiplies its argument by `factor`.

    double = make_multiplier(2)
    double(5) -> 10
    triple = make_multiplier(3)
    triple(5) -> 15
    double(5) -> 10   # each closure remembers its OWN factor
    """
    raise NotImplementedError


def summarize(*numbers: float, round_to: int | None = None) -> float:
    """Return the sum of all positional `numbers`.

    If `round_to` is given (it's keyword-only -- note the bare `*`),
    round the result to that many decimal places using `round()`.

    summarize(1, 2, 3) -> 6
    summarize(1.111, 2.222, round_to=1) -> 3.3
    """
    raise NotImplementedError


def format_full_name(first: str, last: str, *, upper: bool = False) -> str:
    """Return "{first} {last}", or the upper-cased version if upper=True.

    `upper` must be keyword-only -- calling format_full_name("a", "b", True)
    positionally should raise a TypeError (this is enforced by the bare `*`
    in the signature above, you don't need to add anything for this part).
    """
    raise NotImplementedError


def make_counter() -> Callable[[], int]:
    """Return a zero-argument function that returns 1, 2, 3, ... on
    successive calls, starting fresh at 1 each time make_counter() itself
    is called.

    counter_a = make_counter()
    counter_a()  # 1
    counter_a()  # 2
    counter_b = make_counter()
    counter_b()  # 1   -- independent from counter_a
    """
    raise NotImplementedError
