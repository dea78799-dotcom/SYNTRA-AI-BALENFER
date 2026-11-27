from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat_demo():
    response = client.post(
        "/api/v1/chat",
        json={"message": "Xin chào", "mode": "general"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["demo"] is True
    assert data["provider"] == "demo"


def test_chat_rejects_empty_message():
    response = client.post(
        "/api/v1/chat",
        json={"message": "", "mode": "general"}
    )
    assert response.status_code == 422
