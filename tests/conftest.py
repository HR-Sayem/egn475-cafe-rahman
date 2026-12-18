import sqlite3
import pytest

from werkzeug.security import generate_password_hash


@pytest.fixture
def app(tmp_path):
    from app import app as flask_app

    # Create a separate temporary database for testing.
    database_path = tmp_path / "test.sqlite"

    connection = sqlite3.connect(database_path)

    # Create tables and insert sample menu data.
    with open("schema.sql", "r", encoding="utf-8") as file:
        connection.executescript(file.read())

    # Give the sample customer a working password.
    connection.execute(
        "UPDATE users SET password_hash = ? WHERE username = ?",
        (generate_password_hash("Customer12345"), "john")
    )

    # Add a staff account.
    connection.execute(
        """
        INSERT INTO users (username, password_hash, role)
        VALUES (?, ?, ?)
        """,
        (
            "staff",
            generate_password_hash("Staff12345"),
            "staff"
        )
    )

    connection.commit()
    connection.close()

    flask_app.config.update(
        TESTING=True,
        DATABASE=str(database_path),
        SECRET_KEY="test-secret-key"
    )

    yield flask_app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def login(client):
    def _login(username="john", password="Customer12345"):
        return client.post(
            "/login",
            data={
                "username": username,
                "password": password
            },
            follow_redirects=True
        )

    return _login
