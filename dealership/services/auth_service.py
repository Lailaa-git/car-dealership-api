import sqlite3
from datetime import datetime, timedelta, timezone

import jwt
from flask import current_app
from werkzeug.security import check_password_hash, generate_password_hash

from dealership.errors import ApiError
from dealership.repositories import user_repository


def register(email, password, role="customer"):
    if not isinstance(email, str) or "@" not in email:
        raise ApiError("A valid email is required")
    if not isinstance(password, str) or len(password) < 8:
        raise ApiError("Password must be at least 8 characters")
    try:
        return user_repository.add(email.strip().lower(), generate_password_hash(password), role)
    except sqlite3.IntegrityError:
        raise ApiError("Email is already registered", 409)


def login(email, password):
    if not isinstance(email, str) or not isinstance(password, str):
        raise ApiError("Email and password are required")
    user = user_repository.find_by_email(email.strip().lower())
    if user is None or not check_password_hash(user["password_hash"], password):
        raise ApiError("Wrong email or password", 401)
    payload = {
        "sub": str(user["id"]),
        "role": user["role"],
        "exp": datetime.now(timezone.utc) + timedelta(hours=2),
    }
    return jwt.encode(payload, current_app.config["SECRET_KEY"], algorithm="HS256")
