import pytest

from dealership import create_app


@pytest.fixture
def client(tmp_path):
    return create_app({"DATABASE": str(tmp_path / "test.db")}).test_client()


def test_register_and_login(client):
    user = {"email": "kari@example.com", "password": "password123"}

    assert client.post("/auth/register", json=user).status_code == 201
    assert client.post("/auth/register", json=user).status_code == 409
    assert "token" in client.post("/auth/login", json=user).get_json()
    wrong = {**user, "password": "wrongpassword"}
    assert client.post("/auth/login", json=wrong).status_code == 401
