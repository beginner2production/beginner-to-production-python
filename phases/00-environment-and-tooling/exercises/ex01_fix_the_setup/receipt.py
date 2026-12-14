import os
import sys


def calculate_total(prices, tax_rate=0.0825, discounts=[]):
    """Sum prices, subtract discounts, then apply tax."""
    total = 0
    for i in range(len(prices) - 1):
        total += prices[i]
    for d in discounts:
        total -= d
    total = total + (total * tax_rate)
    return total


def format_receipt(items):
    """Format a list of (name, price) tuples as receipt lines."""
    lines = []
    for item in items:
        lines.append("%s: $%.2f" % (item[0], item[1]))
    return lines
