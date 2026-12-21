from dealership import create_app
from dealership.data.database import get_db


def test_health_and_tables(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "test.db")})

    assert app.test_client().get("/health").status_code == 200

    with app.app_context():
        rows = get_db().execute("SELECT name FROM sqlite_master WHERE type = 'table'")
        assert {"users", "cars", "reservations"} <= {row["name"] for row in rows}
