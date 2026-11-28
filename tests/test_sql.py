import sqlite3

from pysec.sql import find_user_by_email


def test_parameterized_user_lookup() -> None:
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, email TEXT)")
    connection.execute("INSERT INTO users VALUES (1, 'learner@example.test')")

    assert find_user_by_email(connection, "learner@example.test") == (
        1,
        "learner@example.test",
    )
    assert find_user_by_email(connection, "missing@example.test") is None


def test_sql_injection_string_is_treated_as_data() -> None:
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (id INTEGER, email TEXT)")
    connection.execute("INSERT INTO users VALUES (1, 'admin@example.test')")

    payload = "' OR 1=1 --"
    assert find_user_by_email(connection, payload) is None
