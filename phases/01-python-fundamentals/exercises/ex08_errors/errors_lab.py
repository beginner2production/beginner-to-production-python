"""Exercise 08: Error Handling.

Run:
    uv run python tools/course.py check 01 ex08_errors
"""

from __future__ import annotations

from typing import Any


class ValidationError(Exception):
    """Base class for every error this module raises on purpose."""


class NegativeAmountError(ValidationError):
    """Raised when an amount is negative."""


def validate_amount(amount: float) -> float:
    """Return `amount` unchanged if it's >= 0.

    Raise NegativeAmountError(f"amount cannot be negative: {amount}")
    if it's negative.
    """
    raise NotImplementedError


def parse_positive_int(raw: str) -> int:
    """Parse `raw` as a positive integer and return it.

    If `raw` isn't a valid integer at all, catch the underlying ValueError
    from int() and re-raise your OWN ValueError with a clearer message,
    e.g. f"not a valid integer: {raw!r}" -- using `raise ... from e` so the
    original cause is preserved.

    If `raw` parses fine but is <= 0, raise
    ValueError(f"expected a positive integer, got {value}").
    """
    raise NotImplementedError


def safe_get(mapping: dict[str, Any], key: str, default: Any = None) -> Any:
    """Return mapping[key] if present, else `default`.

    Do NOT use try/except KeyError for this -- there's a one-line idiom
    that does exactly this (see lesson 08, "when not to use exceptions").
    """
    raise NotImplementedError


def first_valid_amount(raw_amounts: list[str]) -> float:
    """Return the first value in `raw_amounts` that parses as a float AND
    passes validate_amount (i.e. is >= 0).

    Entries that fail to parse as a float, or that are negative, are
    skipped (don't let their exceptions propagate).

    If NONE of `raw_amounts` is valid, raise
    ValidationError("no valid amount found").
    """
    raise NotImplementedError
