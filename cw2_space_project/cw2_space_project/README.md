# CST1510 Coursework 2 — Solar System Planets App

A simple Python and Streamlit application with `bcrypt` user authentication, SQLite storage, OOP classes, and basic CRUD operations on planetary data.

## Project Structure

- `app.py` — Streamlit web app (Login, Register, and Protected Dashboard with table + CRUD).
- `load_data.py` — Loads `DATA/raw.csv` and `DATA/users.txt` into `DATA/app.db`.
- `fetch_data.py` — Fetches live planetary data from the Solar System OpenData API into `DATA/raw.csv`.
- `app_model/` — Object-oriented models (`Database`, `UserManager`, `PlanetRepository`, and `schema.py`).
- `tests/test_app.py` — Automated `pytest` suite testing authentication and CRUD operations.
- `DATA/raw.csv` — Space planets dataset.

## How to Run Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize the SQLite database:**
   ```bash
   python load_data.py
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

4. **Run tests:**
   ```bash
   Python -m pytest
   ```
