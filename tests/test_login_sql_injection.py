from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_login_should_not_allow_sql_injection():
    # Ожидаем, что вход с username, содержащим SQL-комментарий, должен БЫТЬ запрещён.
    payload = {"username": "admin'-- ", "password": "x"}
    resp = client.post("/login", json=payload)
    assert resp.status_code == 401, "SQLi-бэйпас логина должен быть закрыт"
