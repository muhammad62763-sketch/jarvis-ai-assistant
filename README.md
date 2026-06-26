# ⚡ JARVIS AI Voice Assistant

Fully functional AI voice assistant powered by **AssemblyAI** (STT), **Grok AI** (LLM streaming), and **NeonDB** (PostgreSQL memory).

## 🚀 Quick Start

### Step 1 — Add your API keys
Copy `backend/.env.example` → `backend/.env` and fill in:
```
ASSEMBLYAI_API_KEY=your_assemblyai_key
GROK_API_KEY=your_grok_key
DATABASE_URL=postgresql://neondb_owner:...@...neon.tech/neondb?sslmode=require
```

### Step 2 — Start JARVIS
Double-click **`START_JARVIS.bat`**

### Step 3 — Use it!
Browser opens at `http://localhost:3000`
- Click 🎤 to speak
- Or type in the text box

## 🗄️ NeonDB Details
- **Project**: jarvis-ai-assistant  
- **Project ID**: muddy-bar-31085399
- **Region**: us-west-2 (AWS)
- **Tables auto-created**: `conversation_history`, `memory`, `command_log`

## 🛠️ Available Tools
| Tool | Example |
|---|---|
| get_time | "What time is it?" |
| get_system_stats | "Check CPU and RAM" |
| get_battery | "How's my battery?" |
| run_command | "Run command: ipconfig" |
| get_weather | "Weather in Karachi" |
| search_web | "Search Python tutorials" |
| read_file | "Read C:/notes.txt" |
| write_file | "Write hello to C:/test.txt" |

## 🏗️ Architecture
```
Mic → AssemblyAI (real-time STT)
    → Grok grok-3-fast (streaming tokens via SSE)
    → Browser speechSynthesis (instant TTS)
         ↕
      NeonDB (PostgreSQL)
      ├── conversation_history
      ├── memory  
      └── command_log
```

## Requirements
- Python 3.10+
- Node.js 18+
- Windows 10/11
