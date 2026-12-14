"""Reference solution: Exercise 02 -- Control Flow."""

from __future__ import annotations


def fizzbuzz(n: int) -> list[str]:
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def find_first_negative(numbers: list[int]) -> int | None:
    for number in numbers:
        if number < 0:
            found = number
            break
    else:
        return None  # only runs if the loop finished with no `break`
    return found


def classify_age(age: int) -> str:
    if age < 0:
        raise ValueError("age cannot be negative")
    if age < 18:
        return "minor"
    if age < 65:
        return "adult"
    return "senior"


def count_vowels_before_space(text: str) -> int:
    vowels = set("aeiouAEIOU")
    count = 0
    for char in text:
        if char == " ":
            break
        if char not in vowels:
            continue
        count += 1
    return count
