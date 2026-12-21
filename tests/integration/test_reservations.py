from dealership import create_app
from dealership.services import auth_service, car_service


def test_reservation_flow(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "test.db")})
    with app.app_context():
        auth_service.register("boss@example.com", "password123", role="manager")
        auth_service.register("kari@example.com", "password123")
        auth_service.register("ola@example.com", "password123")
        car_service.add_car("Volvo", "V60", 2022, 300000)
        car_service.add_car("Toyota", "Yaris", 2020, 150000)
    client = app.test_client()

    def headers(email):
        body = {"email": email, "password": "password123"}
        token = client.post("/auth/login", json=body).get_json()["token"]
        return {"Authorization": f"Bearer {token}"}

    kari, ola, boss = map(headers, ["kari@example.com", "ola@example.com", "boss@example.com"])

    def reserve(car_id, user):
        return client.post("/reservations", json={"car_id": car_id}, headers=user).status_code

    assert reserve(1, kari) == 201
    assert reserve(1, ola) == 409  # car is taken
    assert reserve(2, kari) == 409  # one active reservation per customer
    assert client.get("/cars").get_json()[1]["status"] == "available"  # rolled back
    assert client.post("/reservations/1/reject", headers=boss).status_code == 200
    assert reserve(1, ola) == 201
    assert client.post("/reservations/2/approve", headers=boss).status_code == 200
    assert client.post("/reservations/2/approve", headers=boss).status_code == 409
