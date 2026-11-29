const API_BASE = window.SYNTRA_API_BASE || "http://127.0.0.1:8000";
const form = document.querySelector("#chat-form");
const input = document.querySelector("#message");
const mode = document.querySelector("#mode");
const messages = document.querySelector("#messages");
const notice = document.querySelector("#notice");
const charCount = document.querySelector("#char-count");
const sendButton = document.querySelector("#send-button");
const newChatButton = document.querySelector("#new-chat");

// Ephemeral client state only. No chat messages or session IDs are persisted.
let sessionId = null;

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

function renderWelcome() {
  const card = document.createElement("div");
  card.className = "welcome-card";
  const symbol = document.createElement("div");
  symbol.className = "welcome-symbol";
  symbol.textContent = "✦";
  const title = document.createElement("h3");
  title.textContent = "Bạn muốn bắt đầu từ đâu?";
  const description = document.createElement("p");
  description.textContent = "Gửi một tin nhắn để thử giao diện SYNTRA AI BALENFER.";
  const suggestions = document.createElement("div");
  suggestions.className = "suggestions";
  suggestions.setAttribute("aria-label", "Gợi ý câu hỏi");
  const prompts = [
    ["Học Python cơ bản", "Giải thích Python cho người mới bắt đầu."],
    ["Sửa lỗi code", "Giúp mình tìm lỗi trong đoạn code Python."],
    ["Lập kế hoạch học tập", "Lập kế hoạch học lập trình trong 7 ngày."]
  ];
  for (const [label, prompt] of prompts) {
    const button = document.createElement("button");
    button.className = "suggestion";
    button.type = "button";
    button.dataset.prompt = prompt;
    button.textContent = label;
    suggestions.appendChild(button);
  }
  card.append(symbol, title, description, suggestions);
  messages.appendChild(card);
}

function resetChat() {
  messages.replaceChildren();
  renderWelcome();
  sessionId = null;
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
      body: JSON.stringify({ message, mode: mode.value, session_id: sessionId })
    });
    if (!response.ok) {
      throw new Error(`API trả về mã ${response.status}`);
    }
    const data = await response.json();
    if (typeof data.reply !== "string" || !data.reply.trim()) {
      throw new Error("Phản hồi API không đúng định dạng");
    }
    if (typeof data.session_id !== "string" || !data.session_id) {
      throw new Error("API không trả về mã phiên hợp lệ");
    }
    sessionId = data.session_id;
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
