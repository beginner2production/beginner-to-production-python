# 08 — Error Handling

Things go wrong: files go missing, users type letters where numbers
belong, networks drop. Exceptions let you handle problems in one sensible
place instead of crashing or, worse, carrying on with bad data.

## The basic shape

```python
try:
    value = int(user_input)
except ValueError:
    print("not a number")
except (KeyError, IndexError) as e:     # several types at once
    print(f"lookup failed: {e}")
else:
    print("runs only if nothing went wrong")
finally:
    print("always runs, so put clean-up here")
```

## Catch the specific error you expect

```python
try:
    risky()
except:            # DON'T: catches everything, even Ctrl+C,
    pass           # and silently hides real bugs like typos

try:
    risky()
except Exception:  # better, but still catches bugs you didn't expect
    pass

try:
    risky()
except ValueError: # best: handles exactly the problem you planned for
    pass
```

Why this matters: a broad `except` with `pass` hides problems. The program
keeps running, quietly producing wrong results, and nobody notices until
much later. It's far better to fail loudly, right where the problem is.

## Your own exceptions

Create exception types for your program's own problems. Callers can then
catch exactly what they care about, and the name explains what happened:

```python
class InsufficientFundsError(Exception):
    def __init__(self, requested, available):
        self.requested = requested
        self.available = available
        super().__init__(f"requested {requested} but only {available} available")

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(amount, balance)
    return balance - amount

try:
    withdraw(100, 150)
except InsufficientFundsError as e:
    print(f"can't withdraw: you need {e.requested - e.available} more")
```

In a real app, give your exceptions a common parent (you'll do this in the
phase project):

```python
class ExpenseTrackerError(Exception):
    """Base class for every error this app raises on purpose."""

class ExpenseNotFoundError(ExpenseTrackerError):
    pass

class InvalidExpenseError(ExpenseTrackerError):
    pass
```

Now `except ExpenseTrackerError:` means "anything we planned for went
wrong." A genuine bug, like an `AttributeError` from a typo, still crashes
loudly so you can find and fix it.

## Keep the original cause: `raise ... from ...`

```python
try:
    config = json.loads(raw_text)
except json.JSONDecodeError as e:
    raise InvalidExpenseError("the config file isn't valid JSON") from e
```

`from e` keeps the original error attached. Whoever debugs it later sees
both your friendly message *and* the underlying cause.

## When not to use exceptions

Exceptions are for unexpected situations. For everyday checks, Python
usually has a simpler tool. For example, use `my_dict.get(key, default)`
instead of wrapping `my_dict[key]` in `try`/`except KeyError`.

## Key takeaways

- Never write a bare `except:`. Catch the most specific error you can.
- Create your own exceptions for your program's expected problems.
- Use `raise ... from e` to keep the original cause.
- Use exceptions for the unexpected, not for routine checks.

**Exercise:** `exercises/ex08_errors/`
