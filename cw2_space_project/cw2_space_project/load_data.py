"""
load_data.py - Initialize SQLite tables and load CSV and user data.
"""
from pathlib import Path
from app_model.db import Database
from app_model.schema import create_tables
from app_model.planets import PlanetRepository
from app_model.users import UserManager

DATA_FOLDER = Path(__file__).parent / "DATA"

if __name__ == "__main__":
    db = Database()
    conn = db.get_connection()
    create_tables(conn)

    repo = PlanetRepository(conn)
    csv_path = DATA_FOLDER / "raw.csv"
    if csv_path.exists():
        count = repo.load_from_csv(csv_path)
        print(f"Loaded {count} planets into the database.")
    else:
        print("DATA/raw.csv not found.")

    users = UserManager(conn)
    moved = users.migrate_users_file(DATA_FOLDER / "users.txt")
    print(f"Migrated {moved} user(s) into the database.")
    db.close()
