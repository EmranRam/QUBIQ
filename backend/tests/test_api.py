import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    for name in ("QUBIQ_TEXT_PROVIDER", "ANTHROPIC_API_KEY", "QUBIQ_TEXT_MODEL"):
        monkeypatch.delenv(name, raising=False)


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_storyboard_uses_stub_by_default():
    response = client.post("/api/v1/storyboard", json={"topic": "ocean"})
    assert response.status_code == 200
    assert response.json()["provider"] == "stub"
    assert "ocean" in response.json()["text"]


def test_blank_topic_is_rejected():
    response = client.post("/api/v1/storyboard", json={"topic": "   "})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "invalid_request"


def test_missing_key_is_reported(monkeypatch):
    monkeypatch.setenv("QUBIQ_TEXT_PROVIDER", "anthropic")
    response = client.post("/api/v1/storyboard", json={"topic": "ocean"})
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "provider_not_configured"
