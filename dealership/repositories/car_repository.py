from dealership.data.database import get_db


def add(make, model, year, price):
    db = get_db()
    cursor = db.execute(
        "INSERT INTO cars (make, model, year, price) VALUES (?, ?, ?, ?)",
        (make, model, year, price),
    )
    db.commit()
    return cursor.lastrowid


def find_all():
    rows = get_db().execute("SELECT * FROM cars ORDER BY id")
    return [dict(row) for row in rows]
