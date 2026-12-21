from dealership.data.database import get_db


def create(car_id, customer_id):
    """Reserve the car and store the reservation in one transaction.

    Returns None if the car is not available.
    """
    db = get_db()
    with db:
        updated = db.execute(
            "UPDATE cars SET status = 'reserved' WHERE id = ? AND status = 'available'",
            (car_id,),
        )
        if updated.rowcount == 0:
            return None
        cursor = db.execute(
            "INSERT INTO reservations (car_id, customer_id) VALUES (?, ?)",
            (car_id, customer_id),
        )
    return cursor.lastrowid


def find(reservation_id):
    return get_db().execute(
        "SELECT * FROM reservations WHERE id = ?", (reservation_id,)
    ).fetchone()


def find_all():
    rows = get_db().execute("SELECT * FROM reservations ORDER BY id")
    return [dict(row) for row in rows]


def set_status(reservation_id, status):
    db = get_db()
    with db:
        db.execute("UPDATE reservations SET status = ? WHERE id = ?", (status, reservation_id))
        if status == "rejected":
            db.execute(
                "UPDATE cars SET status = 'available' WHERE id = "
                "(SELECT car_id FROM reservations WHERE id = ?)",
                (reservation_id,),
            )
