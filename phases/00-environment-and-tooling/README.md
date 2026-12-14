# Phase 00 — Environment & Tooling

Goal: set up your tools the way professional Python projects do, and
understand what each one is for. It takes an afternoon, and it pays off
in every phase after this one.

The good news: this course repository is already set up exactly this way.
As you read each section, open the file it mentions and look at the real
thing.

## 1. `uv`: one tool for Python and packages

Python used to need several separate tools to install packages, create
isolated environments and pin versions. **`uv`** does all of that in one
fast tool:

- `uv sync` installs exactly the versions listed in the lockfile.
- `uv run <command>` runs a command inside the project's environment, with no setup needed.
- `uv add <package>` adds a package (and `uv add --dev <package>` adds a development tool).
- `uv.lock` is the **lockfile**: a record of the exact version of every
  package. Always commit it. It's what makes "works on my machine" become
  "works on every machine."

Try it:

```bash
uv --version
uv run python --version
```

Then open `pyproject.toml` and find the `[dependency-groups]` section,
which lists the course's tools.

Why it matters: without a lockfile, a package can quietly update months
later and break code that used to work. With one, you get the same
versions every time.

## 2. How a project is laid out

This repository is a *course*, so it's organized by phase. The services
you'll build later (and your capstone) will look like this:

```
my-service/
  pyproject.toml
  src/
    my_service/
      __init__.py
      ...
  tests/
    test_*.py
```

Keeping the code inside `src/` makes sure your tests run against the
properly installed package. Phase 01 explains why, and you'll start using
this layout in Phase 02.

## 3. Git, the essentials

Git records snapshots ("commits") of your project, so you can see what
changed, undo mistakes and work with others. If it's new to you, these five
commands cover most daily use:

```bash
git status                    # what changed since the last commit?
git add path/to/file          # include a change in the next commit
git commit -m "Explain why"   # save a snapshot
git log --oneline             # see the history
git diff                      # see changes line by line
```

VS Code's **Source Control** panel (the branch icon on the left side) does
all of this with buttons. It's a great way to learn what each step means.

Good habits that matter on a team:

- **Small commits** with messages that say *why*:
  `"Fix off-by-one in pagination"` beats `"fix bug"`.
- **One branch per piece of work.** Never commit straight to `main` on a shared project.
- **Set up `.gitignore` before your first commit**, so files like `.venv/`
  never get committed. Take a look at this repo's `.gitignore`.
- **Review before you commit:** `git diff --staged` shows exactly what you're about to save.

## 4. `ruff`: linting and formatting

`ruff` does two jobs:

- **Linting** catches likely bugs and messy patterns, like an unused import
  or a variable you never use.
- **Formatting** makes all code look the same, so nobody argues about style.

```bash
uv run ruff check .            # look for problems
uv run ruff check . --fix      # fix the ones it can fix automatically
uv run ruff format .           # format everything
uv run ruff format --check .   # check formatting without changing anything (what CI runs)
```

Open `pyproject.toml` and find `[tool.ruff]`. The comments explain which
rule sets are turned on and why.

## 5. `mypy`: checking your types

Python doesn't check type hints when it runs your code. `mypy` is a
separate tool that reads your hints and spots mismatches, like passing
text where a number is expected, **before** the code ever runs.

```bash
uv run mypy tools
```

This course uses `mypy --strict`, the strictest setting. It can feel picky
at first. Soon it becomes the friend that catches real bugs for you.
Type hints are explained from scratch in Phases 01 and 02.

## 6. `pre-commit`: checks before every commit

`pre-commit` runs your checks automatically each time you commit, so
messy or broken code never even reaches your history:

```bash
uv run pre-commit install          # once per copy of the repo
uv run pre-commit run --all-files  # run every check by hand
```

Open `.pre-commit-config.yaml`. It uses the same `ruff` settings as
`pyproject.toml`, so there's one source of truth.

## 7. Set up VS Code (once)

If you followed `START_HERE.md`, VS Code already suggested the right
extensions (Python, Ruff and Mypy), and this repo's `.vscode/settings.json`
turns on **format on save**. From now on, you'll see problems as squiggly
underlines while you type, instead of discovering them later.

## The exercise

Open `exercises/ex01_fix_the_setup/`. You'll find a small file with several
problems and a test that checks it. Fix it using the tools above. Start
with `ruff check --fix` and `ruff format` (that's how professionals work),
then fix what's left by hand. One bug is a logic error that no tool can
catch, and the test will point you to it.

```bash
uv run python tools/course.py check 00 ex01_fix_the_setup
```

Try it yourself before you look in `solutions/`.

## Checklist before moving on

- [ ] `uv sync` runs without errors
- [ ] `uv run pre-commit install` is done
- [ ] You can say, in one sentence each, what `uv.lock`, `ruff` and `mypy` are for
- [ ] The exercise passes: `uv run python tools/course.py check 00`
