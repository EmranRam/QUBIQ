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


def test_storyboard_uses_topic_aware_stub_by_default():
    response = client.post(
        "/api/v1/storyboard",
        json={"topic": "История искусственного интеллекта", "language": "Russian", "duration": 60},
        headers=INTERNAL_HEADERS,
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["provider"] == "stub"
    assert "AI-модель не вызывалась" in payload["text"]
    assert "История искусственного интеллекта" in payload["text"]
    assert "60 seconds" in payload["text"]
    assert "Зацепка:" in payload["text"]
    assert "Поворотный момент:" in payload["text"]
    assert "1950" in payload["text"]
    assert "1956" in payload["text"]


def test_history_template_has_distinct_sections_and_real_milestones():
    text = client.post(
        "/api/v1/storyboard",
        json={"topic": "История искусственного интеллекта", "language": "Russian"},
        headers=INTERNAL_HEADERS,
    ).json()["text"]
    headings = [line.split(":", 1)[0] for line in text.splitlines() if ":" in line]
    section_headings = headings[2:]
    assert len(section_headings) == 6
    assert len(section_headings) == len(set(section_headings))
    assert "Алан Тьюринг" in text
    assert "Дартмут" in text


def test_topic_categories_use_different_structures():
    history = client.post(
        "/api/v1/storyboard",
        json={"topic": "История космонавтики", "language": "Russian"},
        headers=INTERNAL_HEADERS,
    ).json()["text"]
    technology = client.post(
        "/api/v1/storyboard",
        json={"topic": "Технологии солнечных панелей", "language": "Russian"},
        headers=INTERNAL_HEADERS,
    ).json()["text"]
    assert "Ключевые события:" in history
    assert "Принцип работы:" in technology
    assert history != technology


def test_stub_output_changes_with_topic():
    first = client.post(
        "/api/v1/storyboard",
        json={"topic": "космос", "language": "Russian"},
        headers=INTERNAL_HEADERS,
    ).json()["text"]
    second = client.post(
        "/api/v1/storyboard",
        json={"topic": "роботы", "language": "Russian"},
        headers=INTERNAL_HEADERS,
    ).json()["text"]
    assert first != second
    assert "космос" in first
    assert "роботы" in second


def test_stub_supports_english_and_azerbaijani():
    english = client.post(
        "/api/v1/storyboard",
        json={"topic": "History of artificial intelligence", "language": "English"},
        headers=INTERNAL_HEADERS,
    ).json()["text"]
    azerbaijani = client.post(
        "/api/v1/storyboard",
        json={"topic": "Süni intellekt tarixi", "language": "Azerbaijani"},
        headers=INTERNAL_HEADERS,
    ).json()["text"]
    assert "Hook:" in english
    assert "1956" in english
    assert "Diqqət:" in azerbaijani
    assert "1956" in azerbaijani
    assert "AI model was called" in english
    assert "AI modeli çağırılmayıb" in azerbaijani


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
