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
- **Endpoints:** `GET /` → dynamic homepage message, `GET /health` → `{"status": "ok"}`, `GET/POST /admin` → password-protected HTML form to update homepage message
- **Message storage:** SQLite at `application/data/messages.db` (gitignored); falls back to `"Hello world!"` if absent; logic in `app/message.py` using stdlib `sqlite3`, table `settings(key TEXT PRIMARY KEY, value TEXT)`
- **Admin password:** `ADMIN_PASSWORD` env var
- **Port:** 8080 (macOS reserves 5000 for AirPlay Receiver; 5001 also often occupied by orphaned processes)
- **create_app config:** accepts optional dict to override `DATABASE` and `ADMIN_PASSWORD` (used in tests with `tmp_path`)

**CLAUDE.md changes:** Replaced file-based JSON storage with SQLite; updated `DATABASE` config key and test fixture accordingly.