"""Public API for the `inventory` package -- reference solution."""

from .models import Item
from .operations import total_value

__all__ = ["Item", "total_value"]
