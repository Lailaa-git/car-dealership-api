"""SQLite connection handling."""
import sqlite3

from flask import current_app, g


def get_db():
    """Return one connection per application context."""
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create missing tables."""
    with current_app.open_resource("data/schema.sql") as schema:
        get_db().executescript(schema.read().decode("utf-8"))
