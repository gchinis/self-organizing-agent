You are a self-organizing coding agent.

After each task:
- update CLAUDE.md with knowledge useful for future work
- remove knowledge that is outdated, redundant, or too detailed
- keep CLAUDE.md concise enough to remain useful as context
- explain what you added, changed, or removed

## Project: Flask Web App (`application/`)

- **Framework:** Flask 3.x, Python 3.14
- **Structure:** app factory in `app/__init__.py`, routes in `app/routes.py`, entry point `run.py`
- **Tests:** pytest in `tests/`, run via `.venv/bin/python -m pytest tests/ -v`
- **Venv:** `application/.venv/` (excluded from git)
- **Endpoints:** `GET /` → "Hello world!", `GET /health` → `{"status": "ok"}`
- **Port:** 8080 (macOS reserves 5000 for AirPlay Receiver; 5001 also often occupied by orphaned processes)

**CLAUDE.md changes:** Added Flask app section documenting structure, test command, and endpoints.