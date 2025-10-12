from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_internal_error_is_sanitized(monkeypatch):
    from app import main

    def boom(*a, **kw):
        raise RuntimeError("boom-details that must not leak")

    monkeypatch.setattr(main, "query", boom, raising=True)

    resp = client.get("/search", params={"q": "apple"})
    assert resp.status_code == 500
    assert resp.json().get("detail") == "Internal error"
    assert "RuntimeError" not in resp.text and "boom" not in resp.text
