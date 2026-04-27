import os
import sqlite3

_CREATE = "CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)"
_GET = "SELECT value FROM settings WHERE key = 'message'"
_SET = "INSERT OR REPLACE INTO settings (key, value) VALUES ('message', ?)"


class MessageRepository:
    def __init__(self, db_path):
        self._db_path = db_path

    def _connect(self):
        db_dir = os.path.dirname(self._db_path)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)
        conn = sqlite3.connect(self._db_path)
        conn.execute(_CREATE)
        conn.commit()
        return conn

    def get(self):
        conn = self._connect()
        try:
            row = conn.execute(_GET).fetchone()
            return row[0] if row else None
        finally:
            conn.close()

    def set(self, message):
        conn = self._connect()
        try:
            conn.execute(_SET, (message,))
            conn.commit()
        finally:
            conn.close()
