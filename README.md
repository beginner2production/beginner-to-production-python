# Beginner to Production Python: Free Edition

**Know the basics of Python, like "Hello, world!" and simple if/else
statements, but not sure how to get from there to real, professional code?**
This is the free first part of a hands-on course that takes you from
"I've written a few scripts" to "I can pass a technical interview and write
code for a real company."

It's not a video course. It's a code repository you work through in
**VS Code**. Every exercise comes with tests: you write the code, run one
command, and you know right away whether it works.

## What's free here

| Phase | What you'll learn |
|---|---|
| **00. [Environment & Tooling](phases/00-environment-and-tooling/README.md)** | Set up VS Code, uv, git, ruff, mypy and pre-commit the way professional teams do |
| **01. [Python Fundamentals](phases/01-python-fundamentals/README.md)** | Fill every gap in core Python: types, control flow, functions, collections, comprehensions, strings, classes, errors, modules and files |

That's **10 lessons, 11 auto-graded exercises with reference solutions,
and a real project**: an Expense Tracker command-line app you build and test
yourself. Expect about 15-20 hours of work.

## Start in 15 minutes

```bash
git clone https://github.com/beginner2production/beginner-to-production-python.git
cd beginner-to-production-python
uv sync
uv run python tools/course.py next
```

New to uv or VS Code? [`START_HERE.md`](START_HERE.md) walks you through
everything, step by step.

## How it works

```bash
uv run python tools/course.py next                        # what should I do next?
uv run python tools/course.py check 01 ex04_collections   # grade one exercise
uv run python tools/course.py status                      # see your progress
```

Read a lesson, open its exercise, and make the tests pass. Red means "not
yet". Green means done. Stuck? Every exercise has a reference solution in
`solutions/`, so you're never stuck for long.

## Want the rest? Get the full course

The full course has **12 phases, 80 lessons and 67 auto-graded exercises**,
and it takes you all the way to a web service running live on the internet.

| Phase | What you'll learn |
|---|---|
| 00-01 | Tooling and Python fundamentals (**free, right here**) |
| 02 | Intermediate Python: decorators, generators, type hints, dataclasses, packaging |
| 03 | Data structures & algorithms, with **113 curated interview problems** |
| 04 | Testing: pytest, mocking, property-based tests, and tests that catch real bugs |
| 05 | Architecture & design patterns that keep code easy to change |
| 06 | SQL, SQLAlchemy, FastAPI and auth: build **Taskboard**, a real REST API |
| 07 | Concurrency & performance: threads, async, profiling |
| 08 | Production engineering: Docker, logging, metrics, health checks, CI/CD |
| 09 | Cloud deployment: put Taskboard live, for free, with monitoring |
| 10 | Capstone: design and ship your own portfolio project |
| 11 | Career track: resume, coding & system design interviews, job search |

**[Get the full course for $50 →](https://payhip.com/b/VIx2g)**

One payment, instant download, yours to keep.

## Requirements

- macOS, Windows or Linux
- [VS Code](https://code.visualstudio.com/) and [uv](https://docs.astral.sh/uv/)
  (uv installs Python for you)

## License

Free for your personal learning. You're welcome to share the link to this
repo. Please don't republish or sell the materials. See [`LICENSE`](LICENSE).
