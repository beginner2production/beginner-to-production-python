# 02 — Control Flow

Control flow decides which code runs, and how many times. You've seen
`if` and `for` before. This lesson adds the patterns experienced Python
programmers use every day.

## `if` / `elif` / `else`

Two handy tricks:

```python
# Chained comparisons read like math
if 0 <= age < 18:
    group = "minor"

# A one-line "if" expression, for short choices only
status = "adult" if age >= 18 else "minor"
```

### `match` / `case`

Python 3.10 added `match`, which picks a branch based on the *shape* of a
value:

```python
def handle(command: str) -> None:
    match command.split():
        case ["go", direction]:      # two words, the first is "go"
            move(direction)
        case ["take", *items]:       # "take" followed by any number of words
            take(items)
        case ["quit"]:
            return
        case _:                      # anything else
            print("unknown command")
```

`match` is great for picking apart lists and dicts like this. For simple
value checks, a plain `if`/`elif` is usually clearer.

## Loops

```python
for item in collection:                  # the normal way: loop over the items
    ...

for i, item in enumerate(collection):    # when you also need the position
    ...

for a, b in zip(list_a, list_b):         # walk two lists side by side
    ...
```

If you catch yourself writing `for i in range(len(items)):`, reach for
`enumerate` instead. It's shorter and harder to get wrong.

Use `while` when you loop *until something changes* (like "until the user
types quit"). To repeat something N times, use `for _ in range(n):`.

### `for` ... `else`

A loop can have an `else` block. It runs only if the loop finished
**without** hitting `break`. That makes "search, and handle not-found"
very tidy:

```python
for user in users:
    if user.id == target_id:
        print("found")
        break
else:
    print("not found")   # runs only because we never hit break
```

Without `else`, you'd need an extra `found = False` variable.

### `break` and `continue`

- `break` leaves the loop completely.
- `continue` skips to the next item.

`continue` helps you avoid deep nesting:

```python
# Harder to read: the real work is nested inside an if
for order in orders:
    if order.is_valid:
        process(order)

# Easier to read: skip the bad case first, then do the work
for order in orders:
    if not order.is_valid:
        continue
    process(order)
```

This is called a **guard clause**: deal with the "skip" or "error" case
first, then get on with the main work. It's one of the simplest habits
for writing readable code, and you'll use it everywhere.

## Key takeaways

- Use `enumerate` and `zip` instead of counting indexes by hand.
- A loop's `else` runs when there was no `break`. It's perfect for searches.
- Guard clauses (`if not ok: continue`) keep code flat and readable.
- `match` is for picking apart structured data.

**Exercise:** `exercises/ex02_control_flow/`
