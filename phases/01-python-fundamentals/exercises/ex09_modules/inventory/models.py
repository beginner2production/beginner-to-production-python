"""Domain model for the `inventory` package.

Run:
    uv run python tools/course.py check 01 ex09_modules
"""

from __future__ import annotations


class Item:
    """A single inventory line item.

    TODO: store `name`, `price`, and `quantity` on the instance in
    __init__ (positional args, in that order).
    """

    def __init__(self, name: str, price: float, quantity: int) -> None:
        raise NotImplementedError
