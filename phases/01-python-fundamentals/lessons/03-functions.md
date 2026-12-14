# 03 — Functions

Functions are how you package code so you can reuse it, test it and give
it a name. This lesson covers the options Python gives you for arguments,
and a powerful idea called a **closure**.

## Arguments: positional, keyword and defaults

```python
def greet(name, greeting="Hello", *, loud=False):
    message = f"{greeting}, {name}!"
    return message.upper() if loud else message

greet("Ada")                 # "Hello, Ada!"
greet("Ada", "Hi")           # "Hi, Ada!"
greet("Ada", loud=True)      # "HELLO, ADA!"
greet("Ada", "Hi", True)     # TypeError!
```

The bare `*` means "everything after this must be passed by name." So
callers have to write `loud=True` instead of a mystery `True`. Anyone
reading `greet("Ada", loud=True)` knows exactly what it does, which is why
real codebases use this a lot.

## Any number of arguments: `*args` and `**kwargs`

```python
def total(*numbers, **options):
    # numbers is a tuple of every positional argument: (1, 2, 3)
    # options is a dict of every keyword argument: {"round_to": 2}
    result = sum(numbers)
    if "round_to" in options:
        result = round(result, options["round_to"])
    return result

total(1, 2, 3, round_to=2)
```

You'll often see them used to pass everything along to another function
unchanged. This shows up again with decorators in Phase 02:

```python
def logged(func):
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}")
        return func(*args, **kwargs)   # pass every argument straight through
    return wrapper
```

## Where Python looks up names (scope)

When you use a name, Python looks in four places, in this order:
**L**ocal → **E**nclosing function → **G**lobal → **B**uilt-in ("LEGB").

A function can *read* an outer variable freely. But *assigning* to a name
inside a function makes it local to that function, which causes this
classic surprise:

```python
count = 0

def increment():
    count += 1   # UnboundLocalError: assigning makes `count` local,
                 # and the local one has no value yet
```

You *could* fix it with `global count`, but shared global variables make
programs hard to follow. There's a better tool.

## Closures

A **closure** is an inner function that remembers variables from the
function that created it:

```python
def make_counter():
    count = 0
    def increment():
        nonlocal count   # "count" belongs to make_counter, not to increment
        count += 1
        return count
    return increment

counter = make_counter()
counter()  # 1
counter()  # 2

other = make_counter()
other()    # 1  -- each counter has its own count
```

Each call to `make_counter()` creates a fresh `count`. That's how you get
private state without writing a class. Decorators (Phase 02) are built
on exactly this.

## Functions are values

You can store functions in variables and dicts, pass them to other
functions, and return them:

```python
operations = {"add": lambda a, b: a + b, "sub": lambda a, b: a - b}
operations["add"](2, 3)   # 5
```

`lambda` makes a tiny one-line function. It's perfect for short,
throwaway uses like sorting:

```python
people.sort(key=lambda p: p.age)            # sort by age
people.sort(key=lambda p: (p.age, p.name))  # by age, then by name
```

If it needs a name, a docstring or more than one line, write a normal `def`.

## Key takeaways

- A bare `*` forces keyword arguments, which makes calls easier to read.
- `*args` and `**kwargs` accept (and pass along) any arguments.
- Assigning inside a function creates a local name. Avoid `global`.
- Closures remember variables from where they were created.

**Exercise:** `exercises/ex03_functions/`
