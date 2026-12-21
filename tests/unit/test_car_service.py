import pytest

from dealership.errors import ApiError
from dealership.services.car_service import validate_car


def test_validate_car():
    validate_car("Volvo", "V60", 2022, 300000)
    with pytest.raises(ApiError):
        validate_car("Volvo", "V60", 2022, -1)
    with pytest.raises(ApiError):
        validate_car("", "V60", 2022, 300000)
