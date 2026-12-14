"""Command-line entry point for the `inventory` package.

TODO:
1. Add a relative import of `Item` and `total_value` from this package.
2. Inside `main()` (not at module level!), build a small hardcoded list of
   at least two `Item`s, compute their total value, and print:
       f"Total inventory value: ${total:.2f}"
3. Add the `if __name__ == "__main__":` guard at the bottom, calling
   `main()`.

The test for this exercise checks that just IMPORTING this module prints
nothing -- everything above must happen inside main(), not at module level.
That's the whole point of the __main__ guard (lesson 09).
"""

from __future__ import annotations

# TODO: relative import of Item and total_value


def main() -> None:
    raise NotImplementedError


# TODO: add the __main__ guard here, calling main()
