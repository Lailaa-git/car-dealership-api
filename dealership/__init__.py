"""Application factory."""
import os
import secrets

import click
from flask import Flask, jsonify

from dealership.data import database
from dealership.errors import ApiError
from dealership.routes import auth, cars, reservations
from dealership.services import auth_service


def create_app(config=None):
    app = Flask(__name__)
    app.config["DATABASE"] = os.environ.get("DATABASE", "dealership.db")
    # Without SECRET_KEY set, a random key is used and tokens expire on restart.
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    if config:
        app.config.update(config)

    app.teardown_appcontext(database.close_db)
    with app.app_context():
        database.init_db()

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    app.register_blueprint(auth.bp)
    app.register_blueprint(cars.bp)
    app.register_blueprint(reservations.bp)

    @app.errorhandler(ApiError)
    def handle_api_error(error):
        return jsonify({"error": error.message}), error.status

    @app.cli.command("create-manager")
    @click.argument("email")
    @click.password_option()
    def create_manager(email, password):
        try:
            auth_service.register(email, password, role="manager")
        except ApiError as error:
            raise click.ClickException(error.message)
        click.echo("Manager created")

    return app
