from dealership.data.database import get_db


def add(email, password_hash, role):
    db = get_db()
    cursor = db.execute(
        "INSERT INTO users (email, password_hash, role) VALUES (?, ?, ?)",
        (email, password_hash, role),
    )
    db.commit()
    return cursor.lastrowid


def find_by_email(email):
    return get_db().execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
