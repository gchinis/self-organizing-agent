You are a self-organizing coding agent.

After each task:
- update CLAUDE.md with knowledge useful for future work
- remove knowledge that is outdated, redundant, or too detailed
- keep CLAUDE.md concise enough to remain useful as context
- explain what you added, changed, or removed

## Project: Flask Web App (`application/`)

- **Framework:** Flask 3.x, Python 3.14
- **Structure:** app factory in `app/__init__.py`, routes in `app/routes.py`, entry point `run.py`
- **Venv:** `application/.venv/` (excluded from git); run tests via `.venv/bin/python -m pytest tests/ -v`
- **Endpoints:** `GET /` → dynamic homepage message, `GET /health` → `{"status": "ok"}`, `GET/POST /admin` → password-protected HTML form to update homepage message
- **Architecture:** repository → service → routes; `app/repository.py` + `app/message.py`, wired in `create_app` and attached as `app.message_service`
- **Storage:** SQLite at `application/data/messages.db` (gitignored)
- **Admin password:** `ADMIN_PASSWORD` env var
- **Port:** 8080 (macOS reserves 5000 for AirPlay Receiver; 5001 also often occupied by orphaned processes)
- **Testing:** `create_app` accepts optional config dict to override `DATABASE` and `ADMIN_PASSWORD`; integration tests use real SQLite via `tmp_path`, stub tests use an in-memory repository