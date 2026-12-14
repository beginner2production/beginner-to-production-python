"""Reference solution: Exercise 07 -- OOP Basics."""

from __future__ import annotations

import math


class Shape:
    def area(self) -> float:
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"{type(self).__name__}(area={self.area():.2f})"


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius**2


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    @classmethod
    def square(cls, side: float) -> Rectangle:
        return cls(side, side)


def total_area(shapes: list[Shape]) -> float:
    return sum(shape.area() for shape in shapes)
