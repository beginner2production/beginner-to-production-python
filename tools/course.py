"""Course CLI: run and grade exercises across every phase.

This is the "interactive" part of the course: instead of reading and
trusting a checklist, you run this and get a real pass/fail straight from
pytest.

Usage:
    uv run python tools/course.py next                     # your next unsolved exercise
    uv run python tools/course.py check 01                 # grade a whole phase
    uv run python tools/course.py check 01 ex03_functions  # grade one exercise
    uv run python tools/course.py status                   # progress table (runs everything)
    uv run python tools/course.py list                     # list phases and exercises
    uv run python tools/course.py lint                     # ruff + mypy on your own code
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHASES_DIR = ROOT / "phases"


@dataclass(frozen=True)
class ExerciseResult:
    phase: str
    exercise: str
    passed: bool


def _discover_exercise_dirs(phase_dir: Path) -> list[Path]:
    exercises_dir = phase_dir / "exercises"
    if not exercises_dir.exists():
        return []
    return sorted(p for p in exercises_dir.iterdir() if p.is_dir())


def _run_pytest(path: Path, *, verbose: bool = False) -> bool:
    # verbose=True (used by `check`, where you want to see failures) streams
    # output live. verbose=False (used by `status`, a quick overview across
    # every exercise) stays quiet either way -- a wall of tracebacks for
    # every unsolved exercise would defeat the point of a summary table.
    args = [sys.executable, "-m", "pytest", str(path), "-v" if verbose else "-q"]
    result = subprocess.run(args, cwd=ROOT, capture_output=not verbose, text=True)
    return result.returncode == 0


def cmd_status(_args: argparse.Namespace) -> int:
    phase_dirs = sorted(p for p in PHASES_DIR.iterdir() if p.is_dir())
    results: list[ExerciseResult] = []
    for phase_dir in phase_dirs:
        for ex_dir in _discover_exercise_dirs(phase_dir):
            ex_passed = _run_pytest(ex_dir)
            results.append(ExerciseResult(phase_dir.name, ex_dir.name, ex_passed))

    if not results:
        print("No exercises found yet. Start with phases/00-environment-and-tooling.")
        return 0

    print(f"{'PHASE':38} {'EXERCISE':28} STATUS")
    print("-" * 80)
    for r in results:
        status = "PASS" if r.passed else "FAIL"
        print(f"{r.phase:38} {r.exercise:28} {status}")

    total = len(results)
    passed_count = sum(r.passed for r in results)
    print("-" * 80)
    print(f"{passed_count}/{total} exercises passing ({passed_count / total:.0%})")
    return 0 if passed_count == total else 1


def _lesson_for(phase_dir: Path, exercise: str) -> Path | None:
    lessons = phase_dir / "lessons"
    if lessons.exists():
        for lesson in sorted(lessons.glob("*.md")):
            if f"exercises/{exercise}/" in lesson.read_text(encoding="utf-8"):
                return lesson
    return None


def cmd_next(_args: argparse.Namespace) -> int:
    for phase_dir in sorted(p for p in PHASES_DIR.iterdir() if p.is_dir()):
        for ex_dir in _discover_exercise_dirs(phase_dir):
            if _run_pytest(ex_dir):
                continue
            rel = ex_dir.relative_to(ROOT)
            print(f"Next up: {phase_dir.name} / {ex_dir.name}\n")
            lesson = _lesson_for(phase_dir, ex_dir.name)
            if lesson is not None:
                print(f"  1. Read     {lesson.relative_to(ROOT)}")
            else:
                print(f"  1. Read     {(phase_dir / 'README.md').relative_to(ROOT)}")
            print(f"  2. Edit     {rel}/ (the non-test files; docstrings are the spec)")
            print(
                f"  3. Check    uv run python tools/course.py check {phase_dir.name[:2]} {ex_dir.name}"
            )
            return 0
    print(
        "Every exercise passes. Time for the projects, the capstone (Phase 10) and the career track!"
    )
    return 0


def cmd_list(_args: argparse.Namespace) -> int:
    for phase_dir in sorted(p for p in PHASES_DIR.iterdir() if p.is_dir()):
        exercises = [e.name for e in _discover_exercise_dirs(phase_dir)]
        print(f"{phase_dir.name}")
        for name in exercises:
            print(f"    {name}")
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    matches = [p for p in PHASES_DIR.iterdir() if p.is_dir() and p.name.startswith(args.phase)]
    if not matches:
        print(f"No phase found matching '{args.phase}'.", file=sys.stderr)
        return 2
    phase_dir = matches[0]

    target = phase_dir / "exercises"
    if args.exercise:
        target = target / args.exercise
        if not target.exists():
            print(f"No exercise '{args.exercise}' in {phase_dir.name}.", file=sys.stderr)
            return 2

    ok = _run_pytest(target, verbose=True)
    return 0 if ok else 1


def cmd_lint(_args: argparse.Namespace) -> int:
    # Exercise starters/solutions are excluded from these checks by design
    # (see [tool.ruff]/[tool.mypy] in pyproject.toml) -- `ruff` still sweeps
    # `phases` since its exclude patterns apply; `mypy`'s target is `tools`
    # only until a later phase/your project adds real, checkable app code.
    ruff_result = subprocess.run(["uv", "run", "ruff", "check", "phases", "tools"], cwd=ROOT)
    mypy_result = subprocess.run(["uv", "run", "mypy", "tools"], cwd=ROOT)
    return 0 if ruff_result.returncode == 0 and mypy_result.returncode == 0 else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="course", description="Python course CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    next_p = sub.add_parser("next", help="Find your next unsolved exercise")
    next_p.set_defaults(func=cmd_next)

    list_p = sub.add_parser("list", help="List phases and their exercises")
    list_p.set_defaults(func=cmd_list)

    status_p = sub.add_parser("status", help="Run every exercise's tests, show a progress table")
    status_p.set_defaults(func=cmd_status)

    check_p = sub.add_parser("check", help="Run tests for one phase (optionally one exercise)")
    check_p.add_argument("phase", help="Phase number or prefix, e.g. '01'")
    check_p.add_argument(
        "exercise", nargs="?", default=None, help="Exercise dir name, e.g. 'ex03_functions'"
    )
    check_p.set_defaults(func=cmd_check)

    lint_p = sub.add_parser("lint", help="Run ruff + mypy across the course content")
    lint_p.set_defaults(func=cmd_lint)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
