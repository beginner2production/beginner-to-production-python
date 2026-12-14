# 07 — Object-Oriented Programming Basics

A **class** bundles data together with the functions that work on it.
Each object you create from the class is an **instance**.

## Classes, instances and `self`

```python
class Account:
    bank_name = "First Python Bank"   # CLASS attribute: shared by all accounts

    def __init__(self, owner, balance=0):
        self.owner = owner            # INSTANCE attributes: one set per account
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount

    def __repr__(self):
        return f"Account(owner={self.owner!r}, balance={self.balance})"

acct = Account("Ada")
acct.deposit(50)
```

`__init__` runs when you create an object, and it sets up its data.
`self` is the object itself. Python passes it in for you, so
`acct.deposit(50)` is really `Account.deposit(acct, 50)`.

**Watch out:** class attributes are shared by every instance. A *mutable*
class attribute causes the same bug as a mutable default argument
(lesson 01):

```python
class Cart:
    items = []          # BUG: every Cart shares this one list!

class Cart:
    def __init__(self):
        self.items = []  # correct: each Cart gets its own list
```

## Special ("dunder") methods

Methods with double underscores, like `__init__`, let your objects work
with Python's built-in syntax:

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):           # what you see when debugging or in the REPL
        return f"Vector({self.x}, {self.y})"

    def __str__(self):            # friendly text for print(); falls back to __repr__
        return f"({self.x}, {self.y})"

    def __eq__(self, other):      # makes == work
        return isinstance(other, Vector) and self.x == other.x and self.y == other.y

    def __add__(self, other):     # makes + work
        return Vector(self.x + other.x, self.y + other.y)

    def __len__(self):            # makes len(v) work
        return 2
```

**Always write a `__repr__`.** Without it, printing your object shows
something unhelpful like `<__main__.Account object at 0x1004b2...>`.

## Inheritance

A class can build on another class:

```python
class SavingsAccount(Account):
    def __init__(self, owner, balance=0, interest_rate=0.02):
        super().__init__(owner, balance)   # run Account's __init__ first
        self.interest_rate = interest_rate

    def apply_interest(self):
        self.deposit(self.balance * self.interest_rate)
```

A `SavingsAccount` *is an* `Account`, so `isinstance(savings, Account)` is
`True`. Use inheritance for real "is a" relationships. If you only want to
reuse a couple of methods, it's usually better to give your class an
instance of the other class as an attribute instead. That's called
*composition*, and Phase 05 covers when to use each.

## `@classmethod` and `@staticmethod`

```python
class Account:
    @classmethod
    def from_dict(cls, data):           # another way to create an Account
        return cls(data["owner"], data["balance"])

    @staticmethod
    def is_valid_owner_name(name):      # a helper that needs neither self nor cls
        return bool(name.strip())
```

- A **classmethod** receives the class (`cls`) instead of an instance. Its
  main use is extra constructors like `from_dict` or `from_json`.
- A **staticmethod** receives neither. It's a regular function that lives
  in the class because it's related.

## Key takeaways

- `__init__` sets up an object. `self` is the object.
- Class attributes are shared, so never put a list or dict there.
- Write `__repr__` for every class.
- Inheritance for "is a" relationships. Composition for "has a".
- `@classmethod` for extra constructors.

**Exercise:** `exercises/ex07_oop/`
