"""Exercise 07: OOP Basics.

Run:
    uv run python tools/course.py check 01 ex07_oop
"""

from __future__ import annotations


class Shape:
    """Base class for all shapes. Don't instantiate this directly."""

    def area(self) -> float:
        """Subclasses must override this."""
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{type(self).__name__}(area={self.area():.2f})"


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        """TODO: store `radius` on the instance."""
        raise NotImplementedError

    def area(self) -> float:
        """TODO: return pi * radius^2. Use math.pi."""
        raise NotImplementedError


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        """TODO: store `width` and `height` on the instance."""
        raise NotImplementedError

    def area(self) -> float:
        """TODO: return width * height."""
        raise NotImplementedError

    @classmethod
    def square(cls, side: float) -> Rectangle:
        """TODO: alternate constructor -- return a Rectangle with
        width == height == side. Must use `cls(...)`, not `Rectangle(...)`,
        so subclasses (if any existed) would still work correctly.
        """
        raise NotImplementedError


def total_area(shapes: list[Shape]) -> float:
    """TODO: return the sum of .area() across every shape in `shapes`.

    This function should work on ANY Shape subclass without caring which
    one -- that's the point of polymorphism.
    """
    raise NotImplementedError
