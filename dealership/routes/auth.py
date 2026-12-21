from flask import Blueprint, jsonify, request

from dealership.services import auth_service

bp = Blueprint("auth", __name__, url_prefix="/auth")


def _body():
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else {}


@bp.post("/register")
def register():
    data = _body()
    user_id = auth_service.register(data.get("email"), data.get("password"))
    return jsonify({"id": user_id}), 201


@bp.post("/login")
def login():
    data = _body()
    return jsonify({"token": auth_service.login(data.get("email"), data.get("password"))})
