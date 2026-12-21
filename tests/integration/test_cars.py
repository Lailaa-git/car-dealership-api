from dealership import create_app
from dealership.services import auth_service


def test_only_manager_can_add_car(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "test.db")})
    with app.app_context():
        auth_service.register("boss@example.com", "password123", role="manager")
        auth_service.register("kari@example.com", "password123")
    client = app.test_client()

    def headers(email):
        body = {"email": email, "password": "password123"}
        token = client.post("/auth/login", json=body).get_json()["token"]
        return {"Authorization": f"Bearer {token}"}

    car = {"make": "Volvo", "model": "V60", "year": 2022, "price": 300000}
    assert client.post("/cars", json=car).status_code == 401
    assert client.post("/cars", json=car, headers=headers("kari@example.com")).status_code == 403
    assert client.post("/cars", json=car, headers=headers("boss@example.com")).status_code == 201
    assert client.get("/cars").get_json()[0]["make"] == "Volvo"
