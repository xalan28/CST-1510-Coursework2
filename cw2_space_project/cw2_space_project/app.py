"""
app.py - Simple Streamlit Dashboard for Solar System Planets.
Includes user registration/login and a protected table view with CRUD actions.
"""
from pathlib import Path
import streamlit as st
from app_model.db import Database
from app_model.schema import create_tables
from app_model.users import UserManager
from app_model.planets import PlanetRepository

st.set_page_config(page_title="Planets Dashboard", layout="centered")

# Initialize database and models
DATA_FOLDER = Path(__file__).parent / "DATA"
db = Database()
conn = db.get_connection()
create_tables(conn)

user_manager = UserManager(conn)
planet_repo = PlanetRepository(conn)

# Seed initial data if database is empty
if planet_repo.count_planets() == 0 and (DATA_FOLDER / "raw.csv").exists():
    planet_repo.load_from_csv(DATA_FOLDER / "raw.csv")
user_manager.migrate_users_file(DATA_FOLDER / "users.txt")

# Session state for authentication
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

# ------------------------------------------------------------------------------
# PUBLIC VIEW: REGISTER & LOGIN
# ------------------------------------------------------------------------------
if not st.session_state.logged_in:
    st.title("Solar System Planets App")
    tab_login, tab_register = st.tabs(["Login", "Register"])

    with tab_login:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            if st.form_submit_button("Log In"):
                ok, message = user_manager.login_user(username, password)
                if ok:
                    st.session_state.logged_in = True
                    st.session_state.username = username.strip()
                    st.rerun()
                else:
                    st.error(message)

    with tab_register:
        with st.form("register_form"):
            new_user = st.text_input("New Username")
            new_pass = st.text_input("New Password (min 8 characters)", type="password")
            if st.form_submit_button("Register"):
                ok, message = user_manager.register_user(new_user, new_pass)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

# ------------------------------------------------------------------------------
# PROTECTED VIEW: DASHBOARD TABLE & CRUD
# ------------------------------------------------------------------------------
else:
    col_title, col_logout = st.columns([4, 1])
    col_title.title("Planets Dashboard")
    if col_logout.button("Log Out"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    st.write(f"Logged in as **{st.session_state.username}**")

    # Read and display the data table
    df = planet_repo.get_all_planets()
    st.metric("Total Planets in Database", len(df))
    st.dataframe(df, use_container_width=True, hide_index=True)

        # Display a chart showing planet distances
    st.subheader("Distance of Planets from the Sun")

    chart_data = df.set_index("planet")[["distance_million_km"]]

    st.bar_chart(chart_data)

    st.divider()

    # Simple CRUD actions
    tab_add, tab_update, tab_delete = st.tabs(["Add Planet", "Update Moons", "Delete Planet"])

    with tab_add:
        with st.form("add_planet_form"):
            name = st.text_input("Planet Name")
            p_type = st.selectbox("Type", ["Terrestrial", "Gas Giant", "Ice Giant", "Dwarf Planet"])
            dist = st.number_input("Distance from Sun (Million km)", min_value=0.0, value=5906.0)
            diam = st.number_input("Diameter (km)", min_value=1, value=2376, step=1)
            moons = st.number_input("Moons", min_value=0, value=5, step=1)
            if st.form_submit_button("Add Planet"):
                if not name.strip():
                    st.error("Planet name is required.")
                else:
                    planet_repo.add_planet(name, p_type, float(dist), int(diam), int(moons))
                    st.success(f"Added {name}!")
                    st.rerun()

    with tab_update:
        if not df.empty:
            selected_id = st.selectbox(
                "Select Planet to Update",
                options=df["id"].tolist(),
                format_func=lambda pid: f"ID {pid} - {df.loc[df['id'] == pid, 'planet'].values[0]}",
            )
            new_moons = st.number_input("New Moon Count", min_value=0, value=0, step=1)
            if st.button("Update Moons"):
                planet_repo.update_moons(int(selected_id), int(new_moons))
                st.success("Updated moon count!")
                st.rerun()

    with tab_delete:
        if not df.empty:
            del_id = st.selectbox(
                "Select Planet to Delete",
                options=df["id"].tolist(),
                format_func=lambda pid: f"ID {pid} - {df.loc[df['id'] == pid, 'planet'].values[0]}",
            )
            if st.button("Delete Planet"):
                planet_repo.delete_planet(int(del_id))
                st.success("Deleted planet!")
                st.rerun()
