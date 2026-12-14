# Phase 01 — Python Fundamentals

Goal: fill in every gap in core Python. By the end, you'll be able to read
a typical Python file from a real project without looking anything up, and
write clean code that others are happy to review.

## How this phase is organized

`lessons/` has 10 short reads. Each one ends with a pointer to the matching
exercise. Work through them **in order**, since later lessons build on earlier ones.

| # | Lesson | Exercise |
|---|---|---|
| 1 | [Syntax & Types](lessons/01-syntax-and-types.md) | `ex01_types` |
| 2 | [Control Flow](lessons/02-control-flow.md) | `ex02_control_flow` |
| 3 | [Functions](lessons/03-functions.md) | `ex03_functions` |
| 4 | [Collections](lessons/04-collections.md) | `ex04_collections` |
| 5 | [Comprehensions & Iteration](lessons/05-comprehensions-and-iteration.md) | `ex05_comprehensions` |
| 6 | [Strings & Text](lessons/06-strings-and-text.md) | `ex06_strings` |
| 7 | [OOP Basics](lessons/07-oop-basics.md) | `ex07_oop` |
| 8 | [Error Handling](lessons/08-error-handling.md) | `ex08_errors` |
| 9 | [Modules & Packages](lessons/09-modules-and-packages.md) | `ex09_modules` |
| 10 | [File I/O & pathlib](lessons/10-file-io.md) | `ex10_file_io` |

Run any exercise:

```bash
uv run python tools/course.py check 01 ex01_types
```

Run the whole phase:

```bash
uv run python tools/course.py check 01
```

## Phase project: Expense Tracker CLI

Once all 10 exercises pass, build the project in `project/`. It's a real
command-line app with commands, saved data, input checking, your own
exceptions, and tests you write yourself. The full spec is in
[`project/README.md`](project/README.md). It's the perfect thing to show
someone as proof that you can write a small, correct, tested Python program.

## Done when

- [ ] All 10 exercises pass: `uv run python tools/course.py check 01`
- [ ] `uv run mypy --strict phases/01-python-fundamentals/project` is clean
      on your project code
- [ ] Expense tracker project meets its spec and has its own passing tests
