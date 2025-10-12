from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_login_rate_limit_to_429():
    for _ in range(5):
        r = client.post("/login", json={"username": "u", "password": "bad"})
        assert r.status_code in (401, 429)
    r = client.post("/login", json={"username": "u", "password": "bad"})
    assert r.status_code == 429
