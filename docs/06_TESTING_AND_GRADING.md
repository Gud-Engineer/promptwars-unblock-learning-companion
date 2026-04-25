# 06 — Testing and Grading

## Commands

```powershell
pytest -q
uvicorn app.main:app --reload --port 8080
```

## Grading alignment

| Parameter | Evidence |
|---|---|
| Code Quality | FastAPI, Pydantic contracts, service modules, tests |
| Security | Firebase token verification optional, API key server-side, Secret Manager, input cleanup |
| Efficiency | 2-3 backend calls, fallback mode, no heavy frontend build |
| Testing | pytest for health/start/final/verify |
| Accessibility | semantic HTML, labels, focus states, aria-live, reduced motion |
| Problem Statement Alignment | diagnosis → rescue → verification → recovery |
| Google Services Usage | Cloud Run, Firestore, Firebase Auth, Gemini, Secret Manager |

## Screenshot checklist

- App home screen
- Diagnostic questions
- Blocker reveal
- Rescue path
- Recovery report
- `/health`
- Firestore document in console
- pytest output
