# 05 — Comprehensions & Iteration

Python has a compact way to build lists, sets and dicts from a loop, and
it's one of the language's most-loved features. This lesson also shows
what's really going on when you write `for x in something`.

## Comprehensions

A comprehension is a loop written as a single expression:

```python
squares = [n * n for n in range(10)]                # [0, 1, 4, 9, ...]
evens = [n for n in range(20) if n % 2 == 0]        # with a filter
pairs = [(x, y) for x in range(3) for y in range(3) if x != y]   # two loops

square_set = {n * n for n in range(10)}             # a set comprehension
lengths = {word: len(word) for word in words}       # a dict comprehension
lazy = (n * n for n in range(10**9))                # a generator: computes on demand
```

Compare the first line with the loop version:

```python
squares = []
for n in range(10):
    squares.append(n * n)
```

The comprehension is shorter, says what it builds right at the start, and
runs a little faster too.

**When to write a normal loop instead:** when the logic needs several
conditions, a comment to explain it, or does something besides building
a value (printing, saving, changing other variables). A comprehension
should be readable at a glance.

```python
# Don't do this: it builds a list of Nones just to print things
[print(x) for x in items]

# Do this:
for x in items:
    print(x)
```

## What `for` really does

`for x in thing` works because `thing` is **iterable**: Python can ask it
for an **iterator**, which hands out one item at a time with `next()` and
raises `StopIteration` when it runs out:

```python
it = iter([1, 2, 3])
next(it)   # 1
next(it)   # 2
next(it)   # 3
next(it)   # raises StopIteration -- that's how a for loop knows to stop
```

You'll rarely write this yourself, but it explains an important gotcha:
**an iterator can only be used once.** `map`, `filter`, `zip` and
generators all give you iterators:

```python
doubled = map(lambda x: x * 2, [1, 2, 3])
list(doubled)   # [2, 4, 6]
list(doubled)   # []  -- it's already used up!
```

A list, dict or set is different: you can loop over it as many times as
you like, because each `for` loop gets a fresh iterator.

## `enumerate` and `zip` in more detail

```python
for i, name in enumerate(names, start=1):   # count from 1 instead of 0
    print(f"{i}. {name}")

for name, score in zip(names, scores):       # stops at the SHORTER list
    ...

from itertools import zip_longest
for name, score in zip_longest(names, scores, fillvalue=None):   # keeps going
    ...
```

## A first look at `itertools`

The `itertools` module is full of ready-made loop helpers. You'll use it
a lot in Phases 02 and 03:

```python
from itertools import chain, combinations, permutations

list(chain([1, 2], [3, 4]))         # [1, 2, 3, 4]
list(combinations([1, 2, 3], 2))    # [(1, 2), (1, 3), (2, 3)]
list(permutations([1, 2, 3], 2))    # [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]
```

## Key takeaways

- Use a comprehension for one clear transformation. Use a loop for anything more.
- Iterators (`map`, `zip`, generators) work only once. Lists can be looped over again and again.
- `zip` stops at the shorter list. Use `zip_longest` to keep going.

**Exercise:** `exercises/ex05_comprehensions/`
