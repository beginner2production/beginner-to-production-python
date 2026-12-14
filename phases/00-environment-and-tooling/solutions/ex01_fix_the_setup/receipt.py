"""Receipt calculation helpers -- fixed version.

What changed from the broken starter, and why:

- Removed `import os` / `import sys`: unused imports (ruff F401). Dead
  imports are noise at best and a sign of leftover debugging at worst.
- `discounts: list[float] | None = None`, defaulted inside the function:
  a mutable default argument (`discounts=[]`) is evaluated ONCE at
  function-definition time and shared across every call that doesn't pass
  its own list. If any code path ever mutated it in place (`.append(...)`),
  every future call would see stale data from previous calls. `None` as a
  sentinel is the standard fix (ruff bugbear rule B006 flags this).
- `range(len(prices) - 1)` dropped the last price every time -- a plain
  logic bug. Neither ruff nor mypy can catch this; only a test that checks
  the actual numeric result can. Replaced with `sum(prices)`.
- Added type hints everywhere so `mypy --strict` can verify the function is
  used consistently by its callers.
- Switched `"%s: $%.2f" % (...)` to an f-string: same result, but modern
  Python style (ruff UP031) -- easier to read, and f-strings let you put
  arbitrary expressions directly in the string.
"""

from __future__ import annotations


def calculate_total(
    prices: list[float],
    tax_rate: float = 0.0825,
    discounts: list[float] | None = None,
) -> float:
    """Sum prices, subtract discounts, then apply tax."""
    discounts = discounts if discounts is not None else []
    total = sum(prices) - sum(discounts)
    return total + (total * tax_rate)


def format_receipt(items: list[tuple[str, float]]) -> list[str]:
    """Format a list of (name, price) tuples as receipt lines."""
    return [f"{name}: ${price:.2f}" for name, price in items]
