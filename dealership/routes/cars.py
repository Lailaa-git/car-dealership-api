from flask import Blueprint, jsonify, request

from dealership.auth.auth_middleware import require_auth
from dealership.services import car_service

bp = Blueprint("cars", __name__, url_prefix="/cars")


@bp.get("")
def list_cars():
    return jsonify(car_service.list_cars())


@bp.post("")
@require_auth(role="manager")
def add_car():
    data = request.get_json(silent=True)
    data = data if isinstance(data, dict) else {}
    car_id = car_service.add_car(
        data.get("make"), data.get("model"), data.get("year"), data.get("price")
    )
    return jsonify({"id": car_id}), 201
