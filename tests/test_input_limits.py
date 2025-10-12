from fastapi.testclient import TestClient

from app.db import get_conn
from app.main import app

client = TestClient(app)


def test_search_query_too_long():
    q = "a" * 1000
    r = client.get("/search", params={"q": q})
    assert r.status_code in (400, 422)


def test_login_username_too_long_49():
    payload = {"username": "u" * 49, "password": "p"}
    r = client.post("/login", json=payload)
    assert r.status_code in (400, 422)


def test_login_password_too_long_129():
    payload = {"username": "u", "password": "p" * 129}
    r = client.post("/login", json=payload)
    assert r.status_code in (400, 422)


def test_login_username_password_at_max_edges_ok():
    # создаём пользователя ровно на границах 48/128 и проверяем успешный логин
    uname = "u" * 48
    pwd = "p" * 128
    with get_conn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO users (username, password) VALUES (?, ?)",
            (uname, pwd),
        )
    r = client.post("/login", json={"username": uname, "password": pwd})
    assert r.status_code == 200
    body = r.json()
    assert body.get("user") == uname
    assert body.get("status") == "ok"


def test_login_empty_username_or_password():
    r1 = client.post("/login", json={"username": "", "password": "x"})
    r2 = client.post("/login", json={"username": "x", "password": ""})
    assert r1.status_code in (400, 422)
    assert r2.status_code in (400, 422)
