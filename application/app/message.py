import os
import sqlite3

from flask import current_app

DEFAULT_MESSAGE = "Hello world!"


def _connect():
    db_path = current_app.config["DATABASE"]
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)"
    )
    conn.commit()
    return conn


def get_message():
    conn = _connect()
    try:
        row = conn.execute(
            "SELECT value FROM settings WHERE key = 'message'"
        ).fetchone()
        return row[0] if row else DEFAULT_MESSAGE
    finally:
        conn.close()


def set_message(message):
    conn = _connect()
    try:
        conn.execute(
            "INSERT OR REPLACE INTO settings (key, value) VALUES ('message', ?)",
            (message,),
        )
        conn.commit()
    finally:
        conn.close()
