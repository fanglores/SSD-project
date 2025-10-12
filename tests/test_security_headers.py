# TODO: add report to DV; budet plusom
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_security_headers_present():
    r = client.get("/")
    h = r.headers
    assert h.get("X-Content-Type-Options") == "nosniff"
    assert h.get("X-Frame-Options") == "DENY"
    assert h.get("Referrer-Policy") == "no-referrer"
    assert "default-src 'self'" in (h.get("Content-Security-Policy") or "")
