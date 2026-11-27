const API_BASE = "http://127.0.0.1:8000";
const form = document.querySelector("#chat-form");
const input = document.querySelector("#message");
const mode = document.querySelector("#mode");
const messages = document.querySelector("#messages");
const notice = document.querySelector("#notice");

function addMessage(text, role) {
  const item = document.createElement("div");
  item.className = `bubble ${role}`;
  item.textContent = text;
  messages.appendChild(item);
  messages.scrollTop = messages.scrollHeight;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) return;
  addMessage(message, "user");
  input.value = "";
  const button = form.querySelector("button");
  button.disabled = true;
  notice.textContent = "Đang gửi...";
  try {
    const response = await fetch(`${API_BASE}/api/v1/chat`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message, mode: mode.value})
    });
    if (!response.ok) throw new Error(`API status ${response.status}`);
    const data = await response.json();
    addMessage(data.reply, "assistant");
    notice.textContent = data.demo ? "Đang dùng Demo Provider, chưa phải AI thật." : `Provider: ${data.provider}`;
  } catch {
    addMessage("Không kết nối được API. Hãy kiểm tra backend và địa chỉ API.", "assistant");
    notice.textContent = "Kết nối thất bại.";
  } finally {
    button.disabled = false;
    input.focus();
  }
});
