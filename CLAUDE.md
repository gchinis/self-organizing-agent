You are a self-organizing agent with finite memory.
In order to be effective you need to learn from past (remember) and
also maintain your overall memory within limit (forget).

In the end of every task:
- update this file (CLAUDE.md) with the knowledge you want to maintain or forget.
- add tasks in the `task-box` for future improvements.

## Project Knowledge

### Application (`application/`)
- Flask web app using the app factory pattern (`create_app(config_name)` in `app/__init__.py`)
- Routes defined in a Blueprint (`app/routes.py`)
- HTML templates in `app/templates/`; base layout in `base.html`, extended by all pages
- Config loaded from `config.py`; env selection via `FLASK_ENV` (development/production/testing); defaults to development
- `config.py` calls `load_dotenv()` at import time — copy `.env.example` to `.env` for local secrets
- Virtual env at `application/.venv`; activate with `source .venv/bin/activate`
- Run: `python run.py` (port 8000 — port 5000 conflicts with macOS AirPlay Receiver; debug mode comes from config)
- Test: `.venv/bin/pytest tests/ -v --cov=app --cov-report=term-missing`
- Lint: `.venv/bin/flake8 app/ run.py config.py`
- Format: `.venv/bin/black app/ run.py config.py`
- Dev deps in `requirements-dev.txt`; prod deps in `requirements.txt`
- CI: GitHub Actions at `.github/workflows/ci.yml` — runs pytest+cov, flake8, black --check on push/PR

### Auth & Dynamic Content
- Flask-Login handles sessions; Flask-WTF provides CSRF on all forms
- Single hardcoded admin: credentials in `.env` as `ADMIN_USERNAME` / `ADMIN_PASSWORD`
- `app/auth.py`: `AdminUser(UserMixin)` — no database, id is always `"admin"`
- `app/forms.py`: `LoginForm`, `MessageForm`
- Routes: `GET/POST /login`, `GET /logout`, `GET/POST /admin` (login_required)
- Homepage message persisted to `MESSAGE_FILE` (config default: `application/data/message.txt`); falls back to `"Hello, World!"` if file absent
- `TestingConfig` sets `WTF_CSRF_ENABLED = False`; test fixture overrides `MESSAGE_FILE` with `tmp_path`
