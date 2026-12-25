const messages = document.getElementById('messages');
const form = document.getElementById('chat-form');
const input = document.getElementById('chat-input');
const csrf = document.querySelector('[name=csrfmiddlewaretoken]').value;

function addMsg(text, who) {
  const div = document.createElement('div');
  div.className = 'msg ' + who;
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
  return div;
}

async function send(text) {
  addMsg(text, 'user');
  const typing = addMsg('Typing...', 'bot typing');
  try {
    const res = await fetch('/api/chat/', {
      method: 'POST',
      headers: {'Content-Type': 'application/json', 'X-CSRFToken': csrf},
      body: JSON.stringify({message: text})
    });
    const data = await res.json();
    typing.remove();
    addMsg(data.reply || data.error || 'Something went wrong.', 'bot');
  } catch (e) {
    typing.remove();
    addMsg('Network error. Please try again.', 'bot');
  }
}

form.addEventListener('submit', function (e) {
  e.preventDefault();
  const text = input.value.trim();
  if (!text) return;
  input.value = '';
  send(text);
});

document.querySelectorAll('.quick button').forEach(function (btn) {
  btn.addEventListener('click', function () { send(btn.dataset.q); });
});

document.getElementById('clear-btn').addEventListener('click', async function () {
  await fetch('/api/clear/', {method: 'POST', headers: {'X-CSRFToken': csrf}});
  messages.innerHTML = '';
  addMsg('Chat cleared. Ask me anything about Balasubramani!', 'bot');
});

messages.scrollTop = messages.scrollHeight;
