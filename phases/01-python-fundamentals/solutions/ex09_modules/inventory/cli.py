"""Reference solution: Exercise 09 -- CLI entry point."""

from __future__ import annotations

from .models import Item
from .operations import total_value


def main() -> None:
    items = [Item("Widget", 2.5, 4), Item("Gadget", 10.0, 1)]
    total = total_value(items)
    print(f"Total inventory value: ${total:.2f}")


if __name__ == "__main__":
    main()
