"""Exercise 02: Control Flow.

Run:
    uv run python tools/course.py check 01 ex02_control_flow
"""

from __future__ import annotations


def fizzbuzz(n: int) -> list[str]:
    """Return ["1", "2", "Fizz", "4", "Buzz", ...] up to and including n.

    Multiples of 3 -> "Fizz", multiples of 5 -> "Buzz",
    multiples of both -> "FizzBuzz", everything else -> str(the number).
    """
    raise NotImplementedError


def find_first_negative(numbers: list[int]) -> int | None:
    """Return the first negative number in `numbers`, or None if there
    isn't one.

    Implement this using a for/else loop (see lesson 02) -- no early
    `return` needed inside the else branch, and no extra "found" flag
    variable.
    """
    raise NotImplementedError


def classify_age(age: int) -> str:
    """Return "minor" for 0-17, "adult" for 18-64, "senior" for 65+.

    Raise ValueError if age is negative.
    """
    raise NotImplementedError


def count_vowels_before_space(text: str) -> int:
    """Count vowels (a, e, i, o, u -- case-insensitive) in `text`, but
    STOP counting as soon as you hit the first space character.

    "hello world" -> 2   (just "hello": e, o)
    "sky"         -> 0   (no space, no vowels either way)
    "aeiou xyz"   -> 5
    """
    raise NotImplementedError
