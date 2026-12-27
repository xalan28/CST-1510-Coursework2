
"""
Automated tests for UserManager and PlanetRepository.
Run with: python -m pytest
"""

from app_model.db import Database
from app_model.schema import create_tables
from app_model.users import UserManager
from app_model.planets import PlanetRepository


# Create a separate test database for each test
def setup_test_db(tmp_path):
    db = Database(tmp_path / "test.db")
    conn = db.get_connection()
    create_tables(conn)
    return db, conn


# TEST 1: Empty username should be rejected
def test_empty_username(tmp_path):
    db, conn = setup_test_db(tmp_path)
    users = UserManager(conn)

    ok, message = users.register_user("", "password123")

    assert ok is False
    assert message == "Username cannot be empty."
    db.close()


# TEST 2: Short password should be rejected
def test_short_password(tmp_path):
    db, conn = setup_test_db(tmp_path)
    users = UserManager(conn)

    ok, message = users.register_user("student", "123")

    assert ok is False
    db.close()


# TEST 3: Successful registration
def test_register_user(tmp_path):
    db, conn = setup_test_db(tmp_path)
    users = UserManager(conn)

    ok, message = users.register_user("student1", "password123")

    assert ok is True
    db.close()


# TEST 4: Duplicate username should be rejected
def test_duplicate_username(tmp_path):
    db, conn = setup_test_db(tmp_path)
    users = UserManager(conn)

    users.register_user("student1", "password123")
    ok, message = users.register_user("student1", "password456")

    assert ok is False
    assert message == "Username is already taken."
    db.close()


# TEST 5: Successful login
def test_successful_login(tmp_path):
    db, conn = setup_test_db(tmp_path)
    users = UserManager(conn)

    users.register_user("student1", "password123")
    ok, message = users.login_user("student1", "password123")

    assert ok is True
    db.close()


# TEST 6: Incorrect password should fail
def test_wrong_password(tmp_path):
    db, conn = setup_test_db(tmp_path)
    users = UserManager(conn)

    users.register_user("student1", "password123")
    ok, message = users.login_user("student1", "wrongpass")

    assert ok is False
    db.close()


# TEST 7: Password should be stored as a hash
def test_password_hashing(tmp_path):
    db, conn = setup_test_db(tmp_path)
    users = UserManager(conn)

    users.register_user("student1", "password123")

    cur = conn.cursor()
    cur.execute(
        "SELECT password_hash FROM users WHERE username = ?",
        ("student1",)
    )
    stored_hash = cur.fetchone()[0]

    assert stored_hash != "password123"
    assert users.verify_password("password123", stored_hash)

    db.close()


# TEST 8: Add and read a planet
def test_add_and_read_planet(tmp_path):
    db, conn = setup_test_db(tmp_path)
    repo = PlanetRepository(conn)

    repo.add_planet("Pluto", "Dwarf Planet", 5906.0, 2376, 5)

    df = repo.get_all_planets()

    assert repo.count_planets() == 1
    assert df.iloc[0]["planet"] == "Pluto"
    db.close()


# TEST 9: Update a planet
def test_update_planet(tmp_path):
    db, conn = setup_test_db(tmp_path)
    repo = PlanetRepository(conn)

    repo.add_planet("Pluto", "Dwarf Planet", 5906.0, 2376, 5)

    df = repo.get_all_planets()
    planet_id = int(df.iloc[0]["id"])

    result = repo.update_moons(planet_id, 6)

    updated_df = repo.get_all_planets()

    assert result == 1
    assert int(updated_df.iloc[0]["moons"]) == 6
    db.close()


# TEST 10: Delete a planet
def test_delete_planet(tmp_path):
    db, conn = setup_test_db(tmp_path)
    repo = PlanetRepository(conn)

    repo.add_planet("Pluto", "Dwarf Planet", 5906.0, 2376, 5)

    df = repo.get_all_planets()
    planet_id = int(df.iloc[0]["id"])

    result = repo.delete_planet(planet_id)

    assert result == 1
    assert repo.count_planets() == 0
    db.close()

