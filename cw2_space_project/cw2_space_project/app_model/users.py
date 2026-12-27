"""
users.py - User registration and login using bcrypt hashing.
"""
import sqlite3
import bcrypt


class UserManager:
    """Handles user registration, password hashing, and login verification."""

    def __init__(self, conn):
        self.conn = conn

    def hash_password(self, password):
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
        return hashed.decode("utf-8")

    def verify_password(self, password, stored_hash):
        return bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8"))

    def register_user(self, username, password):
        username = username.strip()
        if not username:
            return False, "Username cannot be empty."
        if len(password) < 8:
            return False, "Password must be at least 8 characters."

        password_hash = self.hash_password(password)
        try:
            cur = self.conn.cursor()
            cur.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
            self.conn.commit()
            return True, "Account created! Please log in."
        except sqlite3.IntegrityError:
            return False, "Username is already taken."

    def login_user(self, username, password):
        cur = self.conn.cursor()
        cur.execute("SELECT password_hash FROM users WHERE username = ?", (username.strip(),))
        row = cur.fetchone()
        if row and self.verify_password(password, row[0]):
            return True, "Welcome back!"
        return False, "Invalid username or password."

    def migrate_users_file(self, path):
        if not path.exists():
            return 0
        added = 0
        with open(path, "r") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                name, password_hash = line.split(",", 1)
                cur = self.conn.cursor()
                cur.execute("SELECT id FROM users WHERE username = ?", (name,))
                if cur.fetchone() is None:
                    cur.execute(
                        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                        (name, password_hash),
                    )
                    added += 1
        self.conn.commit()
        return added
