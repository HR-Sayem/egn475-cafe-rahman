import os
import sqlite3

import click
from flask import current_app, g
from flask.cli import with_appcontext
from werkzeug.security import generate_password_hash


def get_db():
    if "db" not in g:
        database_path = current_app.config["DATABASE"]
        os.makedirs(os.path.dirname(database_path), exist_ok=True)

        g.db = sqlite3.connect(database_path)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")

    return g.db


def close_db(e=None):
    connection = g.pop("db", None)
    if connection is not None:
        connection.close()


def init_db():
    """Create tables and insert repeatable sample data for a fresh prototype database."""
    connection = get_db()

    schema_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "schema.sql"
    )

    with open(schema_path, "r", encoding="utf-8") as schema_file:
        connection.executescript(schema_file.read())

    # These are demo-only accounts. Change the passwords before sharing a live site.
    demo_users = [
        ("john", generate_password_hash("Customer12345"), "customer"),
        ("sarah", generate_password_hash("Customer12345"), "customer"),
        ("michael", generate_password_hash("Customer12345"), "customer"),
        ("staff", generate_password_hash("Staff12345"), "staff"),
    ]

    connection.executemany(
        """
        INSERT INTO users (username, password_hash, role)
        VALUES (?, ?, ?)
        """,
        demo_users
    )

    # Sample orders correspond to the first three customer accounts.
    connection.executemany(
        """
        INSERT INTO orders
        (id, user_id, customer_name, status, notes, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        [
            (101, 1, "John", "Preparing",
             "Please make the sandwich warm.", "2026-11-27 10:00:00"),
            (102, 2, "Sarah", "Ready",
             "No sugar in the cafe con leche.", "2026-11-27 10:10:00"),
            (103, 3, "Michael", "Received",
             "", "2026-11-27 10:20:00"),
        ]
    )

    connection.executemany(
        """
        INSERT INTO order_items (order_id, menu_item_id, quantity)
        VALUES (?, ?, ?)
        """,
        [
            (101, 2, 1),
            (102, 1, 1),
            (103, 4, 2),
        ]
    )

    connection.commit()


@click.command("init-db")
@with_appcontext
def init_db_command():
    init_db()
    click.echo("Initialized the database with sample menu items, demo users, and sample orders.")


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
