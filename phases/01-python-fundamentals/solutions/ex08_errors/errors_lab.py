"""Reference solution: Exercise 08 -- Error Handling."""

from __future__ import annotations

from typing import Any


class ValidationError(Exception):
    """Base class for every error this module raises on purpose."""


class NegativeAmountError(ValidationError):
    """Raised when an amount is negative."""


def validate_amount(amount: float) -> float:
    if amount < 0:
        raise NegativeAmountError(f"amount cannot be negative: {amount}")
    return amount


def parse_positive_int(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as e:
        raise ValueError(f"not a valid integer: {raw!r}") from e

    if value <= 0:
        raise ValueError(f"expected a positive integer, got {value}")
    return value


def safe_get(mapping: dict[str, Any], key: str, default: Any = None) -> Any:
    return mapping.get(key, default)


def first_valid_amount(raw_amounts: list[str]) -> float:
    for raw in raw_amounts:
        try:
            amount = validate_amount(float(raw))
        except (ValueError, NegativeAmountError):
            continue
        return amount
    raise ValidationError("no valid amount found")
