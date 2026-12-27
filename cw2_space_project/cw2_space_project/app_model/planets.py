"""
planets.py - CRUD operations for the planets table.
"""
import pandas as pd


class PlanetRepository:
    """Manages planetary records in SQLite."""

    def __init__(self, conn):
        self.conn = conn

    def load_from_csv(self, csv_path):
        df = pd.read_csv(csv_path)
        cur = self.conn.cursor()
        cur.execute("DELETE FROM planets")
        for _, row in df.iterrows():
            cur.execute(
                """
                INSERT INTO planets (planet, type, distance_million_km, diameter_km, moons)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    row["planet"],
                    row["type"],
                    float(row["distance_million_km"]),
                    int(row["diameter_km"]),
                    int(row["moons"]),
                ),
            )
        self.conn.commit()
        return len(df)

    def count_planets(self):
        cur = self.conn.cursor()
        cur.execute("SELECT COUNT(*) FROM planets")
        return cur.fetchone()[0]

    def get_all_planets(self):
        return pd.read_sql("SELECT * FROM planets", self.conn)

    def add_planet(self, planet, planet_type, distance_million_km, diameter_km, moons):
        cur = self.conn.cursor()
        cur.execute(
            """
            INSERT INTO planets (planet, type, distance_million_km, diameter_km, moons)
            VALUES (?, ?, ?, ?, ?)
            """,
            (planet.strip(), planet_type, distance_million_km, diameter_km, moons),
        )
        self.conn.commit()

    def update_moons(self, planet_id, moons):
        cur = self.conn.cursor()
        cur.execute("UPDATE planets SET moons = ? WHERE id = ?", (moons, planet_id))
        self.conn.commit()
        return cur.rowcount

    def delete_planet(self, planet_id):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM planets WHERE id = ?", (planet_id,))
        self.conn.commit()
        return cur.rowcount
