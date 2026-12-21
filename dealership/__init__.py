"""Application factory."""
import os

from flask import Flask, jsonify

from dealership.data import database


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.environ.get("DATABASE", "dealership.db")
    if config:
        app.config.update(config)

    app.teardown_appcontext(database.close_db)
    with app.app_context():
        database.init_db()

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    return app
