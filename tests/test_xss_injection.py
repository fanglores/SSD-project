from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_echo_should_escape_img_onerror():
    payload = "<img src=x onerror=alert(1)>"
    resp = client.get("/echo", params={"msg": payload})
    # Ни сам тег <img>, ни атрибут onerror не должны рендериться как HTML
    assert "<img" not in resp.text
    assert "onerror" not in resp.text
