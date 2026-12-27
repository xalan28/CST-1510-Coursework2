"""
db.py - Database connection class for SQLite.
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


class Database:
    """Manages the SQLite database connection."""

    def __init__(self, path=DB_PATH):
        self.path = Path(path)
        self.path.parent.mkdir(exist_ok=True)
        self.conn = sqlite3.connect(self.path, check_same_thread=False)

    def get_connection(self):
        return self.conn

    def close(self):
        self.conn.close()
