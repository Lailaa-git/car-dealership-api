from functools import wraps

import jwt
from flask import current_app, g, request

from dealership.errors import ApiError


def require_auth(role=None):
    """Require a valid token and, optionally, a specific role."""

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            header = request.headers.get("Authorization", "")
            if not header.startswith("Bearer "):
                raise ApiError("Missing token", 401)
            try:
                payload = jwt.decode(
                    header[7:], current_app.config["SECRET_KEY"], algorithms=["HS256"]
                )
            except jwt.InvalidTokenError:
                raise ApiError("Invalid or expired token", 401)
            if role and payload["role"] != role:
                raise ApiError("Forbidden", 403)
            g.user_id = int(payload["sub"])
            g.role = payload["role"]
            return fn(*args, **kwargs)

        return wrapper

    return decorator
