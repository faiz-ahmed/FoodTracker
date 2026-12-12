from fastapi.testclient import TestClient

from api.index import app

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_home_open_when_password_unset(monkeypatch) -> None:
    monkeypatch.delenv("APP_PASSWORD", raising=False)
    response = client.get("/")
    assert response.status_code == 200
    assert "Hello World" in response.text


def test_home_requires_basic_auth_when_password_set(monkeypatch) -> None:
    monkeypatch.setenv("APP_USERNAME", "faiz")
    monkeypatch.setenv("APP_PASSWORD", "secret123")

    missing = client.get("/")
    assert missing.status_code == 401

    wrong = client.get("/", auth=("faiz", "wrong"))
    assert wrong.status_code == 401

    valid = client.get("/", auth=("faiz", "secret123"))
    assert valid.status_code == 200
    assert "Hello World" in valid.text
