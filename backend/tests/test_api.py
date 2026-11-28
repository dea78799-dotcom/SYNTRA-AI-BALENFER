from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_reports_current_api_version_and_demo_provider():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "version": "0.3.0",
        "provider": "demo",
        "demo": True,
    }


def test_chat_demo_returns_stable_response_contract():
    response = client.post(
        "/api/v1/chat",
        json={"message": "Xin chào", "mode": "general"},
    )
    assert response.status_code == 200
    data = response.json()
    assert set(data) == {"reply", "provider", "demo"}
    assert isinstance(data["reply"], str) and data["reply"]
    assert data["demo"] is True
    assert data["provider"] == "demo"


def test_chat_supports_each_documented_mode():
    for mode in ("general", "coding", "study"):
        response = client.post(
            "/api/v1/chat",
            json={"message": "Kiểm tra chế độ", "mode": mode},
        )
        assert response.status_code == 200


def test_chat_trims_message_whitespace():
    response = client.post(
        "/api/v1/chat",
        json={"message": "   Xin chào   "},
    )
    assert response.status_code == 200


def test_chat_rejects_empty_or_whitespace_only_message():
    for message in ("", "   \n  "):
        response = client.post(
            "/api/v1/chat",
            json={"message": message, "mode": "general"},
        )
        assert response.status_code == 422


def test_chat_rejects_message_over_4000_characters_without_echoing_input():
    secret_like_text = "x" * 4001
    response = client.post(
        "/api/v1/chat",
        json={"message": secret_like_text, "mode": "general"},
    )
    assert response.status_code == 422
    assert secret_like_text not in response.text
    assert "input" not in response.text


def test_chat_rejects_unknown_mode():
    response = client.post(
        "/api/v1/chat",
        json={"message": "Xin chào", "mode": "unknown"},
    )
    assert response.status_code == 422


def test_chat_rejects_unexpected_request_fields():
    response = client.post(
        "/api/v1/chat",
        json={"message": "Xin chào", "mode": "general", "api_key": "do-not-accept"},
    )
    assert response.status_code == 422
    assert "do-not-accept" not in response.text


def test_openapi_documents_versioned_chat_endpoint():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert schema["info"]["version"] == "0.3.0"
    assert "/api/v1/chat" in schema["paths"]
