document.addEventListener('DOMContentLoaded', function () {
    const toggle = document.getElementById('chatbot-toggle');
    const windowEl = document.getElementById('chatbot-window');
    const closeBtn = document.getElementById('chatbot-close');
    const sendBtn = document.getElementById('chatbot-send');
    const input = document.getElementById('chatbot-input');
    const messages = document.getElementById('chatbot-messages');
    
    
    const appendMessage = (text, cls = 'bot') => {
        const el = document.createElement('div');
        el.className = cls === 'bot' ? 'text-start mb-2' : 'text-end mb-2';
        el.innerHTML = `<div class="p-2 rounded" style="background:#f1f1f1">${text}</div>`;
        messages.appendChild(el);
        messages.scrollTop = messages.scrollHeight;
    };
    
    toggle?.addEventListener('click', () => {
        if (windowEl.style.display === 'none' || !windowEl.style.display) {
            windowEl.style.display = 'block';
        } else {
            windowEl.style.display = 'none';
        }
    });
    
    closeBtn?.addEventListener('click', () => windowEl.style.display = 'none');
    
    let sessionId = null;
    
    sendBtn?.addEventListener('click', async () => {
        const text = input.value.trim();
        if (!text) return;
        appendMessage(text, 'user');
        input.value = '';
        
        try {
            const resp = await fetch('http://127.0.0.1:8001/chatbot/message', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt: text, session_id: sessionId })
            });
            
            const data = await resp.json();
            
            if (!resp.ok) {
                appendMessage(`Errore: ${data.detail || resp.statusText}`, 'bot');
                return;
            }
            
            sessionId = data.session_id || sessionId;
            appendMessage(data.response || JSON.stringify(data), 'bot');
            
        } catch (e) {
            console.error(e);
            appendMessage('Errore di rete o CORS', 'bot');
        }
    });
    
    
    
    // Send on Enter (allow Shift+Enter for newline)
    input?.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendBtn?.click();
        }
    });
});
