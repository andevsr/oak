# 🌳 Oak — My Local Thinking Assistant

Oak is a small side project I’m building for fun — a personal thinking assistant that lives entirely on my Mac.  
I feed it random thoughts, ideas, or reflections, and it helps me organize them and think more clearly.

### What it does (so far)
- Stores every thought I give it in a local SQLite database  
- Understands meaning (not just keywords) using embeddings  
- Uses a local LLM (via Ollama) to reflect on my thoughts  
- Shows everything in a simple FastAPI web app interface  

Everything runs **100% locally** — no cloud, no API calls, just pure local reflection.

### How to run
```bash
uv venv
source .venv/bin/activate
uv add fastapi uvicorn jinja2 sentence-transformers jinja2
uvicorn app:app --reload

