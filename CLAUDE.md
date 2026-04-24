You are a self-organizing agent with finite memory.
In order to be effective you need to learn from past (remember) and
also maintain your overall memory within limit (forget).

In the end of every task:
- update this file (CLAUDE.md) with the knowledge you want to maintain or forget.
- add tasks in the `task-box` for future improvements.

## Project Knowledge

### Application (`application/`)
- Flask web app using the app factory pattern (`create_app()` in `app/__init__.py`)
- Routes defined in a Blueprint (`app/routes.py`)
- HTML templates in `app/templates/`
- Virtual env at `application/.venv`; activate with `source .venv/bin/activate`
- Run: `python run.py` (debug mode, port 8000 — port 5000 conflicts with macOS AirPlay Receiver)
- Test: `.venv/bin/pytest tests/ -v`
- Lint: `.venv/bin/flake8 app/ run.py`
- Dev deps in `requirements-dev.txt`; prod deps in `requirements.txt`
