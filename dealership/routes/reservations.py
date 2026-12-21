from flask import Blueprint, g, jsonify, request

from dealership.auth.auth_middleware import require_auth
from dealership.services import reservation_service

bp = Blueprint("reservations", __name__, url_prefix="/reservations")


@bp.post("")
@require_auth(role="customer")
def reserve():
    data = request.get_json(silent=True)
    data = data if isinstance(data, dict) else {}
    reservation_id = reservation_service.reserve(data.get("car_id"), g.user_id)
    return jsonify({"id": reservation_id}), 201


@bp.get("")
@require_auth(role="manager")
def list_reservations():
    return jsonify(reservation_service.list_reservations())


@bp.post("/<int(max=2147483647):reservation_id>/approve")
@require_auth(role="manager")
def approve(reservation_id):
    reservation_service.decide(reservation_id, "approved")
    return jsonify({"status": "approved"})


@bp.post("/<int(max=2147483647):reservation_id>/reject")
@require_auth(role="manager")
def reject(reservation_id):
    reservation_service.decide(reservation_id, "rejected")
    return jsonify({"status": "rejected"})
