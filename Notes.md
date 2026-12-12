# FoodTracker — Project Notes

## Overview
- **Goal:** A personal, single-user web application (`FoodTracker`) reachable from both laptop and phone on the go.
- **Current Stage:** MVP (`Hello World`) hosted on Vercel with a Python backend, designed to grow iteratively.

## Tech Stack
- **Backend / Web Server:** Python 3.12 with **FastAPI** (`api/index.py`)
- **Hosting:** **Vercel** (Python 3.12 Serverless Function via native FastAPI support)
- **Live URL:** `https://foodtracker-rosy.vercel.app` (protected by Vercel Authentication by default; optional `APP_PASSWORD` HTTP Basic Auth also supported)
- **Version Control:** **Git** + **GitHub** (`https://github.com/faiz-ahmed/FoodTracker`)

## Project Structure
- `api/index.py` — FastAPI application entrypoint (`GET /` returns mobile-friendly `"Hello World"`, `GET /api/health` returns `{"status": "ok"}`)
- `tests/test_app.py` — `pytest` suite covering health check, landing page, and Basic Auth behavior
- `requirements.txt` — Pinned production Python dependencies (`fastapi`, `uvicorn`)
- `requirements-dev.txt` — Local/CI dev dependencies (`pytest`, `httpx`, `ruff`)
- `pyproject.toml` — `pytest` and `ruff` configuration
- `.github/workflows/ci.yml` — GitHub Actions workflow running `ruff` and `pytest` on push/PR
- `.python-version` — Pins Python `3.12` for local (`uv`), CI, and Vercel builds
- `.env.example` — Optional `APP_USERNAME` / `APP_PASSWORD` template for single-user Basic Auth
- `ARCHITECTURE.md` — System and deployment architecture diagram
- `Notes.md` — Living project notes, commands, decisions, and roadmap

## Engineering Guardrails
- **Serverless Persistence (No Local Files / SQLite):** Vercel Serverless Functions run on an ephemeral filesystem. Do **not** store meal logs in local SQLite (`*.db`) or local JSON files—use a managed cloud database (e.g., Neon or Supabase Postgres via `DATABASE_URL`) when adding persistence.
- **No Secrets in `Notes.md`:** `Notes.md` is tracked in Git. **Never** write real passwords, API keys, tokens, or database connection strings here. Keep secrets strictly in `.env` (gitignored) and **Vercel Project Settings -> Environment Variables**.

## Privacy / Single-User Access
- Because Vercel deploys to a public HTTPS URL, `api/index.py` includes an optional HTTP Basic Auth gate.
- Set `APP_USERNAME` and `APP_PASSWORD` in **Vercel Project Settings -> Environment Variables** so only you can open the app from your laptop and phone.
- When `APP_PASSWORD` is unset (e.g., during quick local testing), `GET /` loads directly without prompting.

## Local Development Commands
Create a Python 3.12 virtual environment and install dependencies:
```bash
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -r requirements-dev.txt
```

Run tests and linter before committing:
```bash
ruff check .
ruff format --check .
pytest
```

Run locally (accessible on your laptop at `http://localhost:8000` and on your phone on the same Wi-Fi at `http://<your-mac-ip>:8000`):
```bash
uvicorn api.index:app --reload --host 0.0.0.0 --port 8000
```

## Deployment & GitHub Workflow
1. Commit changes to Git (`git add . && git commit -m "..."`).
2. Push to GitHub (`git push origin main`).
3. Connect the GitHub repository to Vercel (or run `vercel --prod` via the Vercel CLI). Once connected, every push to `main` automatically deploys to Vercel.

## Roadmap (Future Iterations)
- [ ] Add food/meal logging form and daily list UI
- [ ] Add persistent cloud database (e.g., Supabase / Neon Postgres) for Vercel serverless persistence
- [ ] Enhance auth (session cookie or login screen) and mobile PWA manifest ("Add to Home Screen")
- [ ] Add calories/macros or nutrition tracking and daily summaries
