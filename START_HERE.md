# Start Here

About 15 minutes from zero to your first passing exercise.

## 1. Install the tools

**VS Code**: download from <https://code.visualstudio.com/> and install.

**uv** (manages Python, packages and virtual environments; it installs Python for you):

- macOS / Linux, in a terminal:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
- Windows, in PowerShell:
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

Close and reopen your terminal, then check: `uv --version`.

**git**: macOS: run `git --version` (it offers to install the developer
tools if missing). Windows: <https://git-scm.com/download/win>. Linux: your
package manager (`sudo apt install git`).

## 2. Open the course in VS Code

1. Get the code: click **Use this template** (or **Code → Download ZIP**) on
   GitHub, or clone it:
   ```bash
   git clone https://github.com/beginner2production/beginner-to-production-python.git
   ```
2. VS Code → **File → Open Folder…** → choose that folder.
3. When VS Code suggests **recommended extensions**, click **Install All**
   (Python, Ruff, Mypy Type Checker). You can also find them under the
   Extensions panel → "Recommended".

## 3. Install the course toolchain

Open VS Code's terminal (**Terminal → New Terminal**) and run:

```bash
uv sync
```

This creates `.venv/` with the exact Python version and packages the course
uses. If VS Code asks whether to use the new environment, say **yes**, or
press `Ctrl/Cmd+Shift+P` → "Python: Select Interpreter" → pick `.venv`.

Optional but recommended: turn on the pre-commit checks, so ruff and the
other tools run every time you commit:

```bash
uv run pre-commit install
```

## 4. Run your first check

```bash
uv run python tools/course.py next
```

It points you at your first unsolved exercise:
`phases/00-environment-and-tooling/exercises/ex01_fix_the_setup`. Read
[`phases/00-environment-and-tooling/README.md`](phases/00-environment-and-tooling/README.md),
fix the file, and check it:

```bash
uv run python tools/course.py check 00
```

Red output means "not yet". Read the failure, fix, re-run. Green means done.

**Tip:** you can also run any exercise from VS Code's **Testing** panel
(the flask icon), or with `Ctrl/Cmd+Shift+P` → "Tasks: Run Task" →
"Course: what's next?".

## 5. The routine

For every lesson:

1. Read the lesson (`phases/NN-.../lessons/*.md`). Use **Markdown: Open
   Preview** (`Ctrl/Cmd+Shift+V`) for nicer reading.
2. Open the matching exercise file and read its docstrings carefully. They're the spec.
3. Make the tests pass. Don't edit the test files.
4. Stuck for 20+ minutes? Re-read the lesson, read the failing test, *then* peek
   at `solutions/`. Don't paste it in. Close it and write your own.
5. Tick it off in `PROGRESS.md`.

## Pacing

Phase 00 takes an afternoon. Phase 01 takes about 15-20 hours, so 2-4 weeks
at 5-8 hours a week.

## Troubleshooting

| Problem | Fix |
|---|---|
| `uv: command not found` | Reopen the terminal after installing. On Windows, sign out and back in |
| VS Code shows import errors everywhere | Select the `.venv` interpreter (step 3) |
| `ModuleNotFoundError` when running a file directly | Use the `course.py check` commands (they set up paths), or VS Code's Testing panel |
| A test seems wrong | Read it again slowly. Tests are the spec. Edge cases are the point |
