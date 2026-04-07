from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from app.agents.conference_agent import ConferenceAgent

app = FastAPI(title="Conference Management Agent API", description="Vertex AI Multi-Agent Logic for Conference Org")

class UserRequest(BaseModel):
    message: str

class AgentResponse(BaseModel):
    role: str = "assistant"
    content: str

# Instantiate the agent once for simplicity (stateful in a real VPC, but here we provide the structure)
agent = ConferenceAgent()

@app.post("/chat", response_model=AgentResponse)
async def chat_with_agent(req: UserRequest):
    """Processes user input through the multi-agent system."""
    try:
        response_text = agent.handle_user_input(req.message)
        return AgentResponse(content=response_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "ok", "project_id": os.environ.get("GOOGLE_CLOUD_PROJECT", "not-set")}

@app.get("/", response_class=HTMLResponse)
async def root(request: Request):
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Conference Agent | Premium AI</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #6366f1;
            --bg: #0f172a;
            --card: rgba(30, 41, 59, 0.7);
            --text: #f8fafc;
        }
        body {
            font-family: 'Inter', sans-serif;
            background: radial-gradient(circle at top left, #1e1b4b, #0f172a);
            color: var(--text);
            margin: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            overflow: hidden;
        }
        .container {
            width: 90%;
            max-width: 1000px;
            height: 85vh;
            background: var(--card);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 24px;
            display: flex;
            flex-direction: column;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        }
        header {
            padding: 24px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            text-align: center;
        }
        header h1 { font-size: 1.5rem; margin: 0; background: linear-gradient(to right, #818cf8, #c084fc); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        #chat-window {
            flex: 1;
            padding: 24px;
            overflow-y: auto;
            scroll-behavior: smooth;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }
        .message {
            max-width: 80%;
            padding: 12px 18px;
            border-radius: 16px;
            font-size: 0.95rem;
            line-height: 1.5;
            animation: fadeIn 0.3s ease-out;
        }
        .user { align-self: flex-end; background: var(--primary); color: white; border-bottom-right-radius: 4px; }
        .ai { align-self: flex-start; background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.1); border-bottom-left-radius: 4px; }
        
        /* Typing Indicator Animation */
        .typing { display: flex; align-items: center; gap: 4px; min-height: 20px; }
        .dot { width: 6px; height: 6px; background: #818cf8; border-radius: 50%; animation: pulse 1.4s infinite; }
        .dot:nth-child(2) { animation-delay: 0.2s; }
        .dot:nth-child(3) { animation-delay: 0.4s; }

        @keyframes pulse { 0%, 100% { opacity: 0.3; transform: scale(1); } 50% { opacity: 1; transform: scale(1.2); } }
        
        .input-area {
            padding: 24px;
            display: flex;
            gap: 12px;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }
        /* Restored Styles */
        input {
            flex: 1;
            background: rgba(15, 23, 42, 0.5);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 12px 16px;
            color: white;
            outline: none;
            transition: border 0.2s;
        }
        input:focus { border-color: var(--primary); }
        button {
            background: var(--primary);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 0 24px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.1s, opacity 0.2s;
        }
        button:active { transform: scale(0.95); }
        button:hover { opacity: 0.9; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Conference Management Agent</h1>
        </header>
        <div id="chat-window">
            <div class="message ai">👋 Hello! I am your AI Conference Assistant. I can check schedules, manage tasks, and coordinate events. How can I help you today?</div>
        </div>
        <div class="input-area">
            <input type="text" id="user-input" placeholder="Ask about the schedule or add a task..." onkeypress="if(event.key==='Enter') sendMessage()">
            <button id="send-btn" onclick="sendMessage()">Send</button>
        </div>
    </div>

    <script>
        const chatWindow = document.getElementById('chat-window');
        const userInput = document.getElementById('user-input');
        const sendBtn = document.getElementById('send-btn');

        async function sendMessage() {
            const msg = userInput.value.trim();
            if(!msg) return;

            addMessage(msg, 'user');
            userInput.value = '';
            
            // Show typing indicator
            const typingDiv = document.createElement('div');
            typingDiv.className = 'message ai typing-indicator';
            typingDiv.innerHTML = '<div class="typing"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div>';
            chatWindow.appendChild(typingDiv);
            chatWindow.scrollTop = chatWindow.scrollHeight;

            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: msg })
                });
                const data = await response.json();
                
                // Remove typing indicator
                chatWindow.removeChild(typingDiv);
                
                addMessage(data.content || data.detail || 'Error communicating with agent.', 'ai');
            } catch (e) {
                chatWindow.removeChild(typingDiv);
                addMessage('Failed to reach server.', 'ai');
            }
        }

        function addMessage(text, role) {
            const div = document.createElement('div');
            div.className = `message ${role}`;
            div.innerText = text;
            chatWindow.appendChild(div);
            chatWindow.scrollTop = chatWindow.scrollHeight;
        }
    </script>
</body>
</html>
    """

# Optional: Add an endpoint to Seed Data in Cloud Console or via local mock
@app.post("/dev/seed")
async def seed_data():
    """Seeds some initial data into Firestore to test tools."""
    from .db.firestore_client import db
    
    sessions = [
        {"title": "Keynote: Multi-Agent AI", "description": "Future of agents with Gemini", "time": "2026-04-10 09:00", "venue": "Main Hall"},
        {"title": "Workshop: Cloud Run Mastery", "description": "Hands-on container deployment", "time": "2026-04-10 14:00", "venue": "Room 302"},
        {"title": "Networking Event", "description": "Connect with experts over drinks", "time": "2026-04-10 18:30", "venue": "Roof Garden"}
    ]
    
    batch = db.batch()
    for s in sessions:
        doc_ref = db.collection("sessions").document()
        batch.set(doc_ref, s)
    
    batch.commit()
    return {"message": "Database seeded successfully!"}
