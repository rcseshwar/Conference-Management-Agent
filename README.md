# 🤖 Conference Management AI Agent (MVP)

A state-of-the-art, multi-agent AI system built for the **Google Cloud Hackathon**. This agent helps conference organizers and attendees manage tasks, schedules, and information via a premium, responsive web interface.

## 🌟 Key Features
- **Primary Agent Orchestrator**: Powered by **Gemini 2.0 Flash Lite**, capable of multi-turn tool calling and task coordination.
- **Smart Persistence Architecture**: 
  - **Google Cloud Firestore**: Primary database for session and task storage.
  - **Local Smart Cache**: Automatic fallback that persists data during the live session even if cloud connectivity is interrupted.
- **Premium Web UI**: Sleek glassmorphic interface with:
  - **AI Typing Animations**: Real-time pulsing indicator while the agent "thinks."
  - **Glassmorphism**: Modern blur-and-gradient design.
  - **Full Responsiveness**: Works on desktop and mobile.
- **Automated Workflows**: "Remind me," "Schedule this," and "Tell me what's next" all work via natural language.

---

## 🛠️ Technology Stack
- **AI/LLM**: Vertex AI (Gemini 2.0 Flash Lite)
- **Backend**: Python 3.11 + FastAPI
- **Frontend**: HTML5 / Vanilla JS / Glassmorphic CSS
- **Database**: Google Cloud Firestore (Native Mode)
- **Deployment**: Google Cloud Run + Container Registry

---

## 🚀 Getting Started

### 1. Prerequisites & Auth
Ensure your `gcloud` CLI is configured for your project:
```bash
gcloud auth login
gcloud config set project [YOUR_PROJECT_ID]
gcloud auth application-default login
```

### 2. Local Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
python main.py
```
Open **`http://localhost:8080`** in your browser.

### 3. Database Seeding
To populate the conference schedule for your demo, visit the `/dev/seed` endpoint:
```bash
curl -X POST http://localhost:8080/dev/seed
```

---

## ☁️ Deployment to Google Cloud
Use the included automation script to build and deploy to **Cloud Run** in one click:
```bash
chmod +x deploy.sh
./deploy.sh
```

---

## 📝 Demo Flow (Example)
1.  **Ask for info**: "What is the keynote session about?"
2.  **Schedule something**: "Schedule a new talk called 'Future of Agents' for 2 PM in Hall A."
3.  **Verify Memory**: "When is that 'Future of Agents' talk I just added?"
4.  **Add a task**: "Add a task to check the Hall A AV setup for 2 PM."

---

## 📂 Project Structure
- `app/agents/`: Gemini-powered orchestrator logic.
- `app/tools/`: Tool definitions for Calendar, Taks, and Info.
- `app/db/`: Hybrid Firestore + Smart Cache client.
- `app/main.py`: FastAPI routes and Web UI Template.
- `deploy.sh`: Cloud Run automation script.
