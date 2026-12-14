"""Reference solution: Exercise 09 -- operations."""

from __future__ import annotations

from .models import Item


def total_value(items: list[Item]) -> float:
    return sum(item.price * item.quantity for item in items)
