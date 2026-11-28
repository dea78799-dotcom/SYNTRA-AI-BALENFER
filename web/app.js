const API_BASE = window.SYNTRA_API_BASE || "http://127.0.0.1:8000";
const form = document.querySelector("#chat-form");
const input = document.querySelector("#message");
const mode = document.querySelector("#mode");
const messages = document.querySelector("#messages");
const notice = document.querySelector("#notice");
const charCount = document.querySelector("#char-count");
const sendButton = document.querySelector("#send-button");
const newChatButton = document.querySelector("#new-chat");
const welcomeMarkup = messages.innerHTML;

function scrollToLatest() {
  messages.scrollTop = messages.scrollHeight;
}

function addMessage(text, role) {
  const item = document.createElement("div");
  item.className = `message-row ${role}`;
  const bubble = document.createElement("div");
  bubble.className = `bubble ${role}-bubble`;
  bubble.textContent = text;
  item.appendChild(bubble);
  messages.appendChild(item);
  scrollToLatest();
  return item;
}

function updateCounter() {
  charCount.textContent = `${input.value.length} / 4000`;
}

function setBusy(isBusy) {
  sendButton.disabled = isBusy;
  input.disabled = isBusy;
  mode.disabled = isBusy;
  sendButton.querySelector("span").textContent = isBusy ? "Đang gửi" : "Gửi";
  form.setAttribute("aria-busy", String(isBusy));
}

function resetChat() {
  messages.innerHTML = welcomeMarkup;
  notice.textContent = "Demo Provider · Chưa phải AI thật";
  input.value = "";
  updateCounter();
  input.focus();
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message || sendButton.disabled) return;

  addMessage(message, "user");
  input.value = "";
  updateCounter();
  setBusy(true);
  notice.textContent = "Đang kết nối tới máy chủ...";
  const pending = addMessage("BALENFER đang xử lý yêu cầu...", "pending");

  try {
    const response = await fetch(`${API_BASE}/api/v1/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, mode: mode.value })
    });
    if (!response.ok) {
      throw new Error(`API trả về mã ${response.status}`);
    }
    const data = await response.json();
    if (typeof data.reply !== "string" || !data.reply.trim()) {
      throw new Error("Phản hồi API không đúng định dạng");
    }
    pending.remove();
    addMessage(data.reply, "assistant");
    notice.textContent = data.demo
      ? "Demo Provider · Phản hồi mô phỏng, chưa phải AI thật"
      : `Provider: ${data.provider || "Không xác định"}`;
  } catch (error) {
    pending.remove();
    addMessage("Chưa thể kết nối máy chủ. Hãy kiểm tra backend và địa chỉ API rồi thử lại.", "error");
    notice.textContent = "Kết nối thất bại · Kiểm tra backend";
  } finally {
    setBusy(false);
    input.focus();
  }
});

input.addEventListener("input", updateCounter);
input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});

newChatButton.addEventListener("click", resetChat);

messages.addEventListener("click", (event) => {
  const suggestion = event.target.closest("[data-prompt]");
  if (!suggestion) return;
  input.value = suggestion.dataset.prompt;
  updateCounter();
  input.focus();
});

updateCounter();
