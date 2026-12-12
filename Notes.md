# FoodTracker — Project Notes

## Overview
- **Goal:** A personal, single-user web application (`FoodTracker`) reachable from both laptop and phone on the go.
- **Current Stage:** MVP (`Hello World`) hosted on Vercel with a Python backend, designed to grow iteratively.

## Tech Stack
- **Backend / Web Server:** Python 3.11+ with **FastAPI** (`api/index.py`)
- **Hosting:** **Vercel** (Python 3.12 Serverless Function via native FastAPI support)
- **Live URL:** `https://foodtracker-rosy.vercel.app` (protected by Vercel Authentication by default; optional `APP_PASSWORD` HTTP Basic Auth also supported)
- **Version Control:** **Git** + **GitHub** (`https://github.com/faiz-ahmed/FoodTracker`)

## Project Structure
- `api/index.py` — FastAPI application entrypoint (`GET /` returns mobile-friendly `"Hello World"`, `GET /api/health` returns `{"status": "ok"}`)
- `requirements.txt` — Pinned Python dependencies (`fastapi`, `uvicorn`)
- `.python-version` — Pins Python `3.12` for Vercel builds
- `.env.example` — Optional `APP_USERNAME` / `APP_PASSWORD` template for single-user Basic Auth
- `ARCHITECTURE.md` — System and deployment architecture diagram
- `Notes.md` — Living project notes, commands, decisions, and roadmap

## Privacy / Single-User Access
- Because Vercel deploys to a public HTTPS URL, `api/index.py` includes an optional HTTP Basic Auth gate.
- Set `APP_USERNAME` and `APP_PASSWORD` in **Vercel Project Settings -> Environment Variables** so only you can open the app from your laptop and phone.
- When `APP_PASSWORD` is unset (e.g., during quick local testing), `GET /` loads directly without prompting.

## Local Development Commands
Create a virtual environment and install dependencies:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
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
