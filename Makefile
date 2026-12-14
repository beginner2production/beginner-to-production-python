.PHONY: setup next status lint format typecheck projects

setup:
	uv sync
	uv run pre-commit install

next:
	uv run python tools/course.py next

status:
	-uv run python tools/course.py status

lint:
	uv run ruff check .

format:
	uv run ruff format .

# Exercise starters/solutions are excluded from strict mypy by design (see
# pyproject.toml). Add your own project paths here as you build them,
# e.g. phases/01-python-fundamentals/project/expense_tracker
typecheck:
	uv run mypy tools

# Runs every phase project's tests, including acceptance tests (skipped until started)
projects:
	uv run pytest phases/*/project
