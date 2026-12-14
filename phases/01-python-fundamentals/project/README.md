# Phase 01 Project — Expense Tracker CLI

The exercises asked you to fill in function bodies. This project is
different: you build a whole small program, tests included, from a
description. That's much closer to what real work feels like, so take
your time and enjoy it.

## What you're building

A command-line expense tracker:

```bash
uv run python -m expense_tracker add --amount 12.50 --category food --note "lunch"
uv run python -m expense_tracker add --amount 45.00 --category transport
uv run python -m expense_tracker list
uv run python -m expense_tracker list --category food
uv run python -m expense_tracker total
uv run python -m expense_tracker total --category food
uv run python -m expense_tracker delete --id 2
```

Expenses are saved to a JSON file, so they're still there next time you run
the program. The default file is `expenses.json` in the current folder;
make the path configurable.

## Folder structure

Build it as a **package** inside this `project/` folder:

```
project/
  README.md               (this file)
  expense_tracker/
    __init__.py
    __main__.py           # lets `python -m expense_tracker` work
    cli.py                # command-line parsing (argparse) and the commands
    models.py             # the Expense class (or dataclass)
    storage.py            # loading and saving JSON
    exceptions.py         # your own exception classes
  tests/
    test_models.py
    test_storage.py
    test_cli.py
```

Each file has one job: models, storage and the command line stay
separate. That's a small taste of software architecture, which Phase 05
covers properly.

## What it must do

1. **`add`** creates an expense with a required `--amount` (a positive
   number) and `--category` (non-empty text), plus an optional `--note`.
   Each expense gets a unique whole-number `id`. A zero or negative amount
   prints a clear error message (not a traceback) and exits with a
   non-zero exit code.
2. **`list`** prints all expenses, or only one category with `--category`.
   Print one readable line per expense: id, amount, category, note and date.
3. **`total`** prints the sum of all expenses, optionally for one category.
4. **`delete --id N`** removes that expense. If the id doesn't exist, print
   a clear error and exit with a non-zero code. No raw tracebacks.
5. Every expense records the date and time it was added (`datetime.now()`).
6. Data is saved to a JSON file and survives between runs.

## How it should be built (this is the real lesson)

- **Your own exceptions:** create at least `ExpenseTrackerError` (the
  parent), `ExpenseNotFoundError` and `InvalidExpenseError`. Raise them
  from `models` and `storage`. Catch them in `cli`, then print a clean
  message and call `sys.exit(1)`. A user should never see a traceback for
  a problem you expected.
- **No bare `except:`** anywhere.
- **Type hints** on every function. It's great practice for Phase 02.
- **`__main__.py`** plus the `if __name__ == "__main__":` pattern, so
  `python -m expense_tracker` works.
- **Your own tests** covering: adding valid and invalid expenses, listing
  and filtering, totals, deleting (including an id that doesn't exist), and
  saving then loading through a real temporary file (the `tmp_path`
  fixture, like Exercise 10).
- Aim for **90%+ test coverage** of your code:
  ```bash
  uv run pytest phases/01-python-fundamentals/project/tests \
      --cov=phases/01-python-fundamentals/project/expense_tracker \
      --cov-report=term-missing
  ```
- Both tools should be happy:
  ```bash
  uv run ruff check phases/01-python-fundamentals/project
  uv run mypy --strict phases/01-python-fundamentals/project/expense_tracker
  ```

## A good order to build it in

1. `models.py`: the `Expense` class and nothing else.
2. `exceptions.py`: your exception classes. You'll need them almost straight away.
3. `storage.py`: save and load a list of expenses as JSON. Test this on its
   own with `tmp_path` before you touch the command line.
4. `cli.py`: the `add`, `list`, `total` and `delete` commands (argparse
   "subparsers"). Each one calls into `models` and `storage`, and catches
   your exceptions.
5. `__main__.py`: one line that calls your `cli` entry point.
6. Write tests as you go, not all at the end. You'll spot design problems
   ("wait, how do I test this?") much earlier.

## Done when

- [ ] All five commands work as described
- [ ] `ruff check` and `mypy --strict` are both clean
- [ ] Your tests pass and cover the error cases, not only the happy path
- [ ] You can explain, out loud, what each file is for. (If you can't, two
      jobs have probably ended up in one file. Phase 05 shows how to untangle that.)
