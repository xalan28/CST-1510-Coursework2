"""
fetch_data.py - Fetch planet data from the Solar System OpenData API and save to DATA/raw.csv.
"""
from pathlib import Path
import pandas as pd
import requests

URL = "https://api.le-systeme-solaire.net/rest/bodies/"
PARAMS = {"filter[]": "isPlanet,eq,true"}
RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


def fetch_planets():
    """Fetch planetary data from the API and clean it into a DataFrame."""
    try:
        response = requests.get(URL, params=PARAMS, timeout=15)
        response.raise_for_status()
        bodies = response.json().get("bodies", [])
    except requests.RequestException as err:
        print("API request failed:", err)
        return None

    rows = []
    for body in bodies:
        rows.append({
            "planet": body.get("englishName"),
            "type": body.get("bodyType", "Planet"),
            "distance_million_km": round(body.get("semimajorAxis", 0) / 1_000_000, 1),
            "diameter_km": int(round(body.get("meanRadius", 0) * 2)),
            "moons": len(body.get("moons") or []),
        })

    df = pd.DataFrame(rows).dropna(subset=["planet"])
    return df.sort_values("distance_million_km").reset_index(drop=True)


if __name__ == "__main__":
    df = fetch_planets()
    if df is not None and not df.empty:
        RAW_FILE.parent.mkdir(exist_ok=True)
        df.to_csv(RAW_FILE, index=False)
        print(f"Saved {len(df)} planets to {RAW_FILE}")
