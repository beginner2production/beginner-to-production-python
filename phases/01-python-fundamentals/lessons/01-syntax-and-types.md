# 01 — Syntax & Types

Welcome to Phase 01! This lesson covers how Python thinks about values and
variables. It's short, but it explains a surprising number of bugs you'll
meet later.

## Variables are labels

In Python, a variable is a **name that points at a value**. The value has
a type, and the name doesn't:

```python
x = 5        # x points at an int
x = "five"   # now x points at a str. Python allows this (but it's usually confusing)
```

Two words you'll hear a lot:

- **Dynamically typed**: Python checks types while the program runs, not before.
- **Strongly typed**: Python won't quietly mix types for you. `"2" + 2` is
  an error (`TypeError`), not `"22"` or `4`.

## The built-in types to know by heart

| Type | Example | Can it be changed in place? |
|---|---|---|
| `int` | `42` | no |
| `float` | `3.14` | no |
| `bool` | `True` (fun fact: `True == 1`) | no |
| `str` | `"hi"` | no |
| `NoneType` | `None` | n/a |
| `list` | `[1, 2, 3]` | **yes** |
| `tuple` | `(1, 2, 3)` | no |
| `dict` | `{"a": 1}` | **yes** |
| `set` | `{1, 2, 3}` | **yes** |

That last column is about **mutability**. A *mutable* value can be
changed in place. An *immutable* value can't: to "change" it, you make a
new value and point the name at that instead. Keep this column in mind,
because it explains the two surprises below.

## Surprise 1: default values are created once

```python
def add_item(item, basket=[]):   # careful: this list is created only ONCE
    basket.append(item)
    return basket

add_item("apple")   # ['apple']
add_item("banana")  # ['apple', 'banana']  <- the same list, reused every call!
```

The default list is made when Python reads the `def` line, not each time
the function runs. The fix is to use `None` as the default and create the
list inside the function:

```python
def add_item(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket
```

This is one of the most common Python bugs in real code. (You fixed a
version of it in the Phase 00 exercise.)

## Surprise 2: two names, one list

```python
a = [1, 2, 3]
b = a            # b points at the SAME list, not a copy
b.append(4)
print(a)         # [1, 2, 3, 4]  -- a changed too!

c = a.copy()     # a real, independent copy (list(a) or a[:] also work)
c.append(5)
print(a)         # [1, 2, 3, 4]  -- unaffected
```

## `==` versus `is`

- `==` asks: do these two values look the same?
- `is` asks: are these the very same object?

Use `==` to compare values. Use `is` only for `None` (and `True`/`False`):
write `if result is None:`.

## Truthiness

In an `if`, every value counts as true except the "empty or zero" ones:
`False`, `None`, `0`, `0.0`, `""`, `[]`, `()`, `{}` and `set()`. That's why
Python programmers write `if my_list:` to mean "if the list isn't empty."

## f-strings: the way to format text

```python
name, score = "Ada", 97.5
print(f"{name} scored {score:.1f}%")   # Ada scored 97.5%
print(f"{score=}")                      # score=97.5  (handy for debugging)
print(f"{name!r}")                      # 'Ada'  (shows the quotes)
```

You'll still see older styles like `"%s" % name` and `"{}".format(name)` in
existing code. Write new code with f-strings.

## About the `-> type` notes in the exercises

Exercise functions look like this:

```python
def clamp(value: float, low: float, high: float) -> float:
    ...  # you write the body here
```

The `: float` and `-> float` parts are **type hints**. They describe what
goes in and what comes out. You don't need to know the rules yet (Phase 02
covers them). For now, read them as helpful notes. In this phase you only
write the function *bodies*.

## Key takeaways

- A variable is a name pointing at a value. The value has the type.
- Know which types are mutable. Never use a mutable default like `[]`.
- Assigning a list to a new name doesn't copy it. Use `.copy()`.
- `==` compares values. `is` is for `None`.
- Use f-strings to format text.

**Exercise:** `exercises/ex01_types/`
