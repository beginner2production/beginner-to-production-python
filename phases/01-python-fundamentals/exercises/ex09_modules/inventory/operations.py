"""Operations over inventory Items.

TODO: this module needs `Item` from the sibling `models` module. Add a
RELATIVE import at the top of this file (see lesson 09):

    from .models import Item
"""

from __future__ import annotations

# TODO: add `from .models import Item` here


def total_value(items: list[Item]) -> float:
    """Return the sum of price * quantity across all items."""
    raise NotImplementedError
