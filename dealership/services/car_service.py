from datetime import date

from dealership.errors import ApiError
from dealership.repositories import car_repository


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def validate_car(make, model, year, price):
    for name, value in (("make", make), ("model", model)):
        if not isinstance(value, str) or not value.strip():
            raise ApiError(f"{name} is required")
    if not _is_int(year) or not 1900 <= year <= date.today().year + 1:
        raise ApiError("year is invalid")
    if not _is_int(price) or not 0 < price <= 100_000_000:
        raise ApiError("price must be a positive whole number (max 100 000 000)")


def add_car(make, model, year, price):
    validate_car(make, model, year, price)
    return car_repository.add(make.strip(), model.strip(), year, price)


def list_cars():
    return car_repository.find_all()
