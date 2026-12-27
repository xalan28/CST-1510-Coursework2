"""
schema.py - Creates the database tables.
"""


def create_tables(conn):
    """Create the users and planets tables if they do not exist."""
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS planets (
            id                  INTEGER PRIMARY KEY AUTOINCREMENT,
            planet              TEXT NOT NULL,
            type                TEXT NOT NULL,
            distance_million_km REAL NOT NULL,
            diameter_km         INTEGER NOT NULL,
            moons               INTEGER NOT NULL
        )
    """)
    conn.commit()
