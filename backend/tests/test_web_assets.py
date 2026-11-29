from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "web"


def test_chat_page_exposes_accessible_core_controls():
    html = (WEB / "index.html").read_text(encoding="utf-8")
    for required in (
        'lang="vi"',
        'id="messages"',
        'id="chat-form"',
        'id="message"',
        'id="mode"',
        'id="send-button"',
        'id="new-chat"',
        'aria-live="polite"',
    ):
        assert required in html


def test_chat_client_keeps_api_contract_and_safe_text_rendering():
    js = (WEB / "app.js").read_text(encoding="utf-8")
    assert "/api/v1/chat" in js
    assert "session_id: sessionId" in js
    assert "sessionId = null" in js
    assert "sessionId = data.session_id" in js
    assert "bubble.textContent = text" in js
    assert "innerHTML =" not in js


def test_chat_styles_include_mobile_layout():
    css = (WEB / "style.css").read_text(encoding="utf-8")
    assert "@media (max-width: 760px)" in css
    assert ".composer textarea" in css
    assert ".message-row.user" in css
