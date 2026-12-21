CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    email         TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role          TEXT NOT NULL CHECK (role IN ('customer', 'manager'))
);

CREATE TABLE IF NOT EXISTS cars (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    make   TEXT NOT NULL,
    model  TEXT NOT NULL,
    year   INTEGER NOT NULL,
    price  INTEGER NOT NULL CHECK (price > 0),
    status TEXT NOT NULL DEFAULT 'available'
           CHECK (status IN ('available', 'reserved'))
);

CREATE TABLE IF NOT EXISTS reservations (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    car_id      INTEGER NOT NULL REFERENCES cars (id),
    customer_id INTEGER NOT NULL REFERENCES users (id),
    status      TEXT NOT NULL DEFAULT 'pending'
                CHECK (status IN ('pending', 'approved', 'rejected'))
);

-- A customer and a car can each have only one active reservation.
CREATE UNIQUE INDEX IF NOT EXISTS one_active_per_customer
    ON reservations (customer_id) WHERE status != 'rejected';
CREATE UNIQUE INDEX IF NOT EXISTS one_active_per_car
    ON reservations (car_id) WHERE status != 'rejected';
