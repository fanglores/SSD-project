# tests/test_login_positive.py
from fastapi.testclient import TestClient

from app.db import get_conn
from app.main import app

client = TestClient(app)


def test_login_positive_inserts_seed_user():
    # Гарантируем наличие пользователя "good"/"secret" в текущей app.db
    with get_conn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO users (username, password) VALUES (?, ?)",
            ("good", "secret"),
        )
    r = client.post("/login", json={"username": "good", "password": "secret"})
    assert r.status_code == 200
    assert r.json().get("user") == "good"
