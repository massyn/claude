---
name: python
description: Python coding conventions - plain scripts run as `python <script>.py`, Python 3.10+, type hints, stdlib-first dependencies, python-dotenv configuration, a run.sh that builds the .venv and starts the app, logging in except blocks, black/ruff formatting, Makefile targets, and pytest testing. Use whenever writing, modifying, reviewing or testing Python code (.py files, requirements.txt, pyproject.toml, Makefile targets for a Python project), including Flask apps, scripts and CLIs - even if the user doesn't say "Python" explicitly.
---

# Python development

## Language and dependencies

- Target Python 3.10+ unless the project specifies otherwise.
- Prefer stdlib over third-party libraries unless there is a clear, justified reason.
- Use type hints on all function signatures.

## Project layout

Write plain scripts. Someone must be able to run one with `python <script>.py`, with no package to
install and no `-m`. A Flask app follows the `flask` skill (`run.py` and an `app/` package) instead.

```
<project>/
  <script>.py            # what you run; ends with `if __name__ == "__main__":`
  <concern>.py           # only when a script is too big for one file
  requirements.txt
  run.sh  README.md  .env.example  .gitignore
  tests/
  etc/  data/  .cache/   # as the devops skill's repository layout describes
```

- **One script, one file.** Start with a single file at the root. Split it only when it grows enough
  that the `engineering` skill's size guidance applies, into modules beside it with plain imports
  (`from <concern> import ...`). The script that gets run stays obvious.
- **The entry point is `if __name__ == "__main__":`** in the script itself, calling `main()`. No
  `__main__.py`, no `src/`, no `[project.scripts]`, no `pip install -e .`.
- **Name the script after what it does**, and never after a standard library or dependency module
  (`secrets.py`, `logging.py`): it would replace that module for everything run from the folder.
- **Tests import the script directly.** Set `pythonpath = ["."]` under `[tool.pytest.ini_options]`
  in `pyproject.toml`.
- Paths to bundled files are resolved from the script (`Path(__file__).parent / "themes"`), so it
  runs from any folder; paths to user data come from the environment (see Configuration).
- **The exception is a package published to PyPI**, which needs a package folder and
  `pyproject.toml` to be installable.
- **Existing projects that don't follow this: report, don't move.** List the drift as a finding and
  restructure only when the user says so.

## Configuration

- Configuration is externalised (environment or config files), never hardcoded in business logic.
- Add `from dotenv import load_dotenv` to all solutions, and call `load_dotenv()` in the entry point
  before any configuration is read.
- **NEVER read `.env` - ever.** No Read tool, `cat`, `grep`, `head`, `python`, or any other way of
  opening or printing it. Checking that it exists (`[ -f .env ]`) is the limit. Use `.env.example`
  to see which keys are expected, and ask the user to check a value if debugging needs one.
- Read file locations from the environment, with defaults from the repository layout in the devops
  skill: downloads, models and caches under `.cache/`, produced output under `data/`, committed
  configuration under `etc/` (e.g. `os.getenv("MODEL_DIR", ".cache/models")`).

## Virtual environment and run script

- The virtual environment lives in `.venv/`. Do not create it by hand - give every runnable project a
  `run.sh` at the repository root that builds it on first run, installs dependencies and starts the
  entry point. It works on Linux, macOS and Windows (Git Bash):

  ```bash
  #!/usr/bin/env bash
  # Create the virtual environment if needed, install dependencies and start the app.
  set -euo pipefail

  cd "$(dirname "$0")"

  VENV_DIR="${VENV_DIR:-.venv}"
  PYTHON="${PYTHON:-python3}"
  command -v "$PYTHON" >/dev/null 2>&1 || PYTHON=python

  if [ ! -d "$VENV_DIR" ]; then
      echo "Creating virtual environment in $VENV_DIR"
      "$PYTHON" -m venv "$VENV_DIR"
  fi

  # Linux/macOS use bin/, Windows (Git Bash) uses Scripts/
  if [ -x "$VENV_DIR/bin/python" ]; then
      VENV_PYTHON="$VENV_DIR/bin/python"
  else
      VENV_PYTHON="$VENV_DIR/Scripts/python"
  fi

  "$VENV_PYTHON" -m pip install -q --upgrade pip
  "$VENV_PYTHON" -m pip install -q -r requirements.txt

  exec "$VENV_PYTHON" script.py "$@"   # replace with the script's name
  ```

- Change only the last line to suit the project. A Flask app uses `run.py`. Keep the rest as is.
  `run.sh` is a convenience: the script must still run with `python <script>.py`.
- Call the venv's interpreter directly (`$VENV_PYTHON -m pip`, `$VENV_PYTHON <script>.py`) - never rely on
  `activate` or on whichever `python`/`pip` is first on `PATH`.
- Commit it executable with LF line endings (`git update-index --chmod=+x run.sh` on Windows).
- Use the same `.venv/bin/python` / `.venv/Scripts/python` interpreter for any other commands you
  run in the project (tests, linters, one-off scripts).

## Error handling and logging

- Prefer returning errors or raising specific exceptions over silent failures or bare `except:`.
- Log meaningful events and errors at appropriate levels with `logging`; avoid print debugging.
- In an `except` block, use `logger.exception(...)` (no `exc`/`%s` interpolation needed) instead of
  `logger.error(..., exc)` - it captures the full traceback automatically, which a formatted error
  message alone discards.

## Formatting, linting and build

- Format with `black`, lint with `ruff`.
- If a `Makefile` is present with `lint`, `format`, `test`, or `build` targets, run them after completing
  your task and confirm they pass - do not proceed if they fail.

## Testing

- Test conservatively. Not every function needs a test.
- The project's `CLAUDE.md` sets the testing regime - what gets tested, which commands run and when.
  Follow it.
- Where it sets none, test only logic where a bug would be costly or hard to spot: branching, parsing,
  calculations, security checks. No tests for configuration, documentation, plumbing or thin wrappers,
  and no throwaway check scripts - a check worth keeping is a real test.
- Use `pytest`. Do not write tests that trivially pass without asserting meaningful behaviour.
