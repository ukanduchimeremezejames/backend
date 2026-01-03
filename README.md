# GRNBenchFlow — Minimal FastAPI Backend

This scaffold is a minimal, runnable FastAPI backend inspired by the GRNBenchFlow description.

Quick start (recommended - uses SQLite):

1. Create and activate a virtualenv (Windows PowerShell):
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

2. Install dependencies:
   pip install -r requirements.txt

3. Start the server:
   uvicorn app.main:app --reload

4. Open http://localhost:8000/ to verify.

Optional: use Docker Compose to bring up Postgres + API (edit `.env` or `.env.example`).
