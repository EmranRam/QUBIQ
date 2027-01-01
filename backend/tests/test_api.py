import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.providers.anthropic import extract_message_text
from app.providers.base import ProviderError

client = TestClient(app)
INTERNAL_HEADERS = {"X-QUBIQ-Internal-Token": "test-internal-token"}


@pytest.fixture(autouse=True)
def clean_env(monkeypatch):
    for name in ("QUBIQ_TEXT_PROVIDER", "ANTHROPIC_API_KEY", "QUBIQ_TEXT_MODEL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("QUBIQ_INTERNAL_TOKEN", "test-internal-token")


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_api_rejects_requests_without_internal_token():
    response = client.post("/api/v1/storyboard", json={"topic": "ocean"})
    assert response.status_code == 401


def test_storyboard_uses_stub_by_default():
    response = client.post("/api/v1/storyboard", json={"topic": "ocean"}, headers=INTERNAL_HEADERS)
    assert response.status_code == 200
    assert response.json()["provider"] == "stub"
    assert "DEMO" in response.json()["text"]
    assert "ocean" in response.json()["text"]


def test_blank_topic_is_rejected():
    response = client.post("/api/v1/storyboard", json={"topic": "   "}, headers=INTERNAL_HEADERS)
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "invalid_request"


def test_missing_key_is_reported(monkeypatch):
    monkeypatch.setenv("QUBIQ_TEXT_PROVIDER", "anthropic")
    response = client.post("/api/v1/storyboard", json={"topic": "ocean"}, headers=INTERNAL_HEADERS)
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "provider_not_configured"


def test_anthropic_complete_response_is_extracted():
    payload = {
        "stop_reason": "end_turn",
        "content": [{"type": "text", "text": "A complete script."}],
    }
    assert extract_message_text(payload) == "A complete script."


def test_anthropic_truncated_response_is_rejected():
    payload = {
        "stop_reason": "max_tokens",
        "content": [{"type": "text", "text": "An incomplete script."}],
    }
    with pytest.raises(ProviderError) as error:
        extract_message_text(payload)
    assert error.value.code == "provider_incomplete"
