# Unblock — Python + Firebase + Firestore Scaffold

This version avoids Node/npm completely.

It uses:

- Python FastAPI app
- Server-rendered HTML/CSS/JS
- Firebase browser anonymous auth via CDN, optional
- Firebase Admin token verification on backend, optional
- Cloud Firestore Python client for saving sessions
- Gemini Python SDK, optional
- Cloud Run deployment
- Fallback mode so the demo works even without Gemini/Auth/Firestore locally

## Core flow

```text
Stuckness Intake → Diagnostic Questions → Blocker Reveal → Rescue Path → Verification → Recovery Report
```

## Local run

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
uvicorn app.main:app --reload --port 8080
```

Open:

```text
http://127.0.0.1:8080
```

Health:

```text
http://127.0.0.1:8080/health
```

## Firestore local note

For local Firestore writes with your Google credentials:

```powershell
gcloud auth application-default login
$env:GOOGLE_CLOUD_PROJECT="your-gcp-project-id"
```

The app works without this in memory fallback mode.

## Cloud Run deploy

See `docs/03_CLOUD_RUN_DEPLOYMENT_WINDOWS.md`.
