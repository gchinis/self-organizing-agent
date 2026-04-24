# Self-Organizing Agent

An experiment in giving an AI agent (Claude Code) finite memory and watching it self-organize to build a project over multiple sessions.

## The Concept

The agent is instructed to treat `CLAUDE.md` as its working memory — updating it at the end of every task to retain useful knowledge and discard what's no longer needed. It also manages a task backlog in `task-box/` and archives completed work to `task-done/`. This simulates a development workflow where the agent picks up where it left off across sessions without unlimited context.

## Repository Structure

```
CLAUDE.md              # Agent's persistent memory (updated each session)
task-box/              # Pending tasks for future sessions
task-done/             # Completed task records
application/           # The Flask app the agent built
```

## The Application

A Flask web app built incrementally by the agent across multiple sessions:

- Public homepage displaying a configurable message
- Admin login with session-based auth (Flask-Login + Flask-WTF CSRF)
- Admin panel to update the homepage message (persisted to disk)
- Environment-based config (`development` / `production` / `testing`)
- CI via GitHub Actions (pytest + coverage, flake8, black)

### Running locally

```bash
cd application
cp .env.example .env        # set ADMIN_USERNAME, ADMIN_PASSWORD, SECRET_KEY
source .venv/bin/activate   # or create: python -m venv .venv && pip install -r requirements.txt
python run.py               # serves on http://localhost:8000
```

### Running tests

```bash
cd application
.venv/bin/pytest tests/ -v --cov=app --cov-report=term-missing
```

## Sessions

| Session | Task |
|---------|------|
| 1 | Skeleton Flask app with tests, linting, CI |
| 2 | Environment config, `.env` secrets, black, coverage |
| 3 | Admin login, session auth, dynamic homepage message |
