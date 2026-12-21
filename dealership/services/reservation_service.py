import sqlite3

from dealership.errors import ApiError
from dealership.repositories import reservation_repository


def reserve(car_id, customer_id):
    if not isinstance(car_id, int) or isinstance(car_id, bool) or not 0 < car_id < 2**31:
        raise ApiError("car_id must be a positive whole number")
    try:
        reservation_id = reservation_repository.create(car_id, customer_id)
    except sqlite3.IntegrityError:
        raise ApiError("You already have an active reservation", 409)
    if reservation_id is None:
        raise ApiError("Car is not available", 409)
    return reservation_id


def list_reservations():
    return reservation_repository.find_all()


def decide(reservation_id, status):
    reservation = reservation_repository.find(reservation_id)
    if reservation is None:
        raise ApiError("Reservation not found", 404)
    if reservation["status"] != "pending":
        raise ApiError("Reservation is already decided", 409)
    reservation_repository.set_status(reservation_id, status)
