import sqlite3

from pysec.sql import find_user_by_email

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE users (id INTEGER, email TEXT)")
connection.execute("INSERT INTO users VALUES (?, ?)", (1, "learner@example.test"))
print(find_user_by_email(connection, "learner@example.test"))
print(find_user_by_email(connection, "' OR 1=1 --"))
