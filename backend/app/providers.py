from typing import Protocol


class AIProvider(Protocol):
    name: str
    is_demo: bool

    def reply(self, message: str, mode: str) -> str:
        ...


class DemoProvider:
    """Deterministic placeholder. Not a real language model."""

    name = "demo"
    is_demo = True

    def reply(self, message: str, mode: str) -> str:
        labels = {
            "general": "Trợ lý tổng quát",
            "coding": "Trợ lý lập trình",
            "study": "Trợ lý học tập",
        }
        return (
            f"[BẢN DEMO - {labels[mode]}] "
            "API SYNTRA AI BALENFER đã nhận tin nhắn. "
            "Chưa kết nối mô hình AI thật ở phiên bản 0.1.0."
        )
