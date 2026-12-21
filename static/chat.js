
const form = document.getElementById("chat-form");
const input = document.getElementById("message");
const messages = document.getElementById("messages");
const clearButton = document.getElementById("clear-chat");

const welcomeMessage =
  "Hello! 👋 Welcome to VSB Engineering College. How can I help you with your college enquiries today?";

function addBubble(text, who) {
  const div = document.createElement("div");
  div.className = `bubble ${who}`;

  if (who === "bot") {
    const avatar = document.createElement("span");
    avatar.className = "message-avatar";
    avatar.textContent = "✦";

    const content = document.createElement("div");
    content.className = "message-content";
    content.textContent = text;

    div.appendChild(avatar);
    div.appendChild(content);
  } else {
    div.textContent = text;
  }

  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
  return div;
}

function showTyping() {
  const typing = document.createElement("div");
  typing.className = "bubble bot typing-bubble";
  typing.id = "typing-indicator";

  typing.innerHTML = `
    <span class="message-avatar">✦</span>
    <div class="typing-dots">
      <span></span>
      <span></span>
      <span></span>
    </div>
  `;

  messages.appendChild(typing);
  messages.scrollTop = messages.scrollHeight;
}

function hideTyping() {
  const typing = document.getElementById("typing-indicator");
  if (typing) typing.remove();
}

async function sendMessage(text) {
  if (!text.trim()) return;

  addBubble(text, "user");
  input.value = "";
  input.focus();

  const sendButton = form.querySelector("button");
  sendButton.disabled = true;

  showTyping();

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message: text })
    });

    if (!response.ok) {
      throw new Error("Server error");
    }

    const data = await response.json();

    hideTyping();
    addBubble(
      data.answer || "Sorry, I couldn't find an answer. Please try another question.",
      "bot"
    );

  } catch (error) {
    hideTyping();
    addBubble(
      "Unable to connect to the server. Please try again.",
      "bot"
    );
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", event => {
  event.preventDefault();
  sendMessage(input.value);
});

document.querySelectorAll(".suggestions button").forEach(button => {
  button.addEventListener("click", () => {
    sendMessage(button.textContent);
  });
});

if (clearButton) {
  clearButton.addEventListener("click", () => {
    messages.innerHTML = "";

    const welcome = document.createElement("div");
    welcome.className = "bubble bot";

    const avatar = document.createElement("span");
    avatar.className = "message-avatar";
    avatar.textContent = "✦";

    const content = document.createElement("div");
    content.className = "message-content";
    content.textContent = welcomeMessage;

    welcome.appendChild(avatar);
    welcome.appendChild(content);

    messages.appendChild(welcome);
    input.value = "";
    input.focus();
  });
}
