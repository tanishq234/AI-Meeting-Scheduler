# 🤖 AI Meeting Scheduler

A smart web application that uses AI to analyze group chat conversations and automatically schedule meetings based on participants' availability. It detects intent, extracts proposed times and days using NLP, and finalizes meetings when a majority agrees. The tool includes a Streamlit-based frontend and a FastAPI backend with persistent storage and email simulation.

---

## 🧠 Key Features

- Group chat interface for multiple users
- AI agent to detect meeting intent and suggest common time slots
- Natural language understanding for day/time extraction
- Conflict resolution and majority agreement logic
- FastAPI backend with SQLite database for persistence
- Streamlit frontend for real-time interaction
- Simulated confirmation emails to participants

---

## 🗂️ Project Structure

```bash
📂 ai-meeting-scheduler
├── 📂 backend
│   ├── backend.py               # FastAPI app with endpoints
│   ├── database.py              # SQLAlchemy models and DB logic
│   ├── ai_analyzer.py           # AI agent logic to analyze chat
│   ├── Email_sender.py          # Simulated email sender
│   ├── initial_data.py          # Inserts test users and messages
│   └── propvivo_meetings.db     # SQLite database file
│
├── 📂 frontend
│   └── app.py                   # Streamlit app for UI
│
├── 📂 config
│   └── requirements.txt         # Python dependencies
│
└── 📜 README.md                 # Project overview and documentation

