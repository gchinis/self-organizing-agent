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
- **Message storage:** SQLite at `application/data/messages.db` (gitignored); table `settings(key TEXT PRIMARY KEY, value TEXT)`
- **Layers:** `app/repository.py` → `MessageRepository(db_path)` handles SQLite (no Flask context); `app/message.py` → `MessageService(repository)` owns `DEFAULT_MESSAGE` fallback; routes use `current_app.message_service`
- **Wiring:** `create_app` instantiates `MessageRepository` + `MessageService` and attaches as `app.message_service`
- **Admin password:** `ADMIN_PASSWORD` env var
- **Port:** 8080 (macOS reserves 5000 for AirPlay Receiver; 5001 also often occupied by orphaned processes)
- **create_app config:** accepts optional dict to override `DATABASE` and `ADMIN_PASSWORD` (used in tests with `tmp_path`)
- **Tests:** integration tests use real SQLite via `tmp_path`; stub tests swap `app.message_service` with `MessageService(InMemoryRepository())` — no DB needed; service unit tests exercise `MessageService` directly

**CLAUDE.md changes:** Added repository/service layer; updated storage, wiring, and test descriptions.