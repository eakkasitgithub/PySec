"""SQLite query example demonstrating parameterized SQL."""

import sqlite3


def find_user_by_email(connection: sqlite3.Connection, email: str) -> tuple | None:
    """Look up a user using a bound parameter, not string interpolation."""
    cursor = connection.execute(
        "SELECT id, email FROM users WHERE email = ?",
        (email,),
    )
    return cursor.fetchone()
