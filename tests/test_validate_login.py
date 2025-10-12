from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_login_username_too_long():
    payload = {"username": "u" * 256, "password": "x"}
    r = client.post("/login", json=payload)
    assert r.status_code in (400, 422)
