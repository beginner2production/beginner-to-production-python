# 09 — Modules & Packages

As programs grow, you split them across files. Python calls each file a
**module**, and a folder of modules a **package**.

## Module = a file, package = a folder

Any `.py` file is a module. A folder with an `__init__.py` file in it (even
an empty one) is a package:

```
expense_tracker/
  __init__.py
  models.py       # the Expense class
  storage.py      # loading and saving
  cli.py          # the command-line interface
```

```python
# inside cli.py
from expense_tracker.models import Expense
from expense_tracker import storage
```

## Ways to import

```python
import json                   # use it as json.loads(...)
import json as j              # a nickname; only for well-known ones like np or pd
from json import loads, dumps # bring specific names in directly
from json import *            # avoid: you can't tell where names came from
```

For anything more than a couple of names, prefer `import module` and then
`module.thing()`. When you read `storage.save(...)` months later, you can
see where `save` lives.

## `if __name__ == "__main__":`

Every module has a built-in variable called `__name__`. When you run a
file directly (`python cli.py`), `__name__` is `"__main__"`. When another
file imports it, `__name__` is the module's own name. This check lets one
file work both as a script and as an importable module:

```python
def main():
    args = parse_args()
    run(args)

if __name__ == "__main__":
    main()
```

Without it, merely importing `cli` (from a test, say) would run the whole
program by accident.

## Absolute and relative imports

```python
# Absolute: spells out the full path. Clear and preferred.
from expense_tracker.models import Expense

# Relative: only works inside a package
from .models import Expense      # a module in the same package
from ..shared import helpers     # a module one level up
```

Use absolute imports by default. They're clearer, and they keep working
when files move around.

## Why projects use a `src/` folder (from Phase 02 on)

```
my_project/
  pyproject.toml
  src/
    my_project/
      __init__.py
      ...
  tests/
```

If your package sits at the top of the project, Python might import it
straight from the folder, even when it isn't installed properly. Then
packaging mistakes (like a forgotten file) stay hidden until a user installs
it. Putting the code under `src/` means your tests use the *installed*
version, so mistakes show up right away.

## Key takeaways

- A file is a module. A folder with `__init__.py` is a package.
- Prefer `import module` and `module.thing()`. Avoid `import *`.
- The `__name__ == "__main__"` check makes a file safe to both run and import.
- Use absolute imports, and the `src/` layout for anything you'll package.

**Exercise:** `exercises/ex09_modules/`. You'll split a small script into a
proper package with correct imports and a `__main__` check. The tests
import your package to confirm it works.
