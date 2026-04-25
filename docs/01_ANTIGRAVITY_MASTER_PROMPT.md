# 01 — Antigravity Master Prompt

Paste this into Antigravity after extracting the folder.

```text
We are building PromptWars Main Challenge.

Challenge:
Learning Companion — Create an intelligent assistant that helps users learn new concepts effectively. The system should personalize content and adapt to user pace and understanding.

Product:
Unblock — diagnosis-first learning companion.

Repository:
./unblock_python_firebase_firestore

Important context:
We are avoiding Node/npm. This is a Python FastAPI app with Firebase/Firestore integration and Cloud Run deployment.

Tasks:
1. Inspect the repository.
2. Do not rewrite from scratch.
3. Run Python local setup only inside ./unblock_python_firebase_firestore.
4. Run pytest -q.
5. Run uvicorn app.main:app --reload --port 8080.
6. Open browser and verify full flow:
   intake → diagnostic questions → blocker reveal → rescue path → recovery report.
7. Then guide Cloud Run deployment using docs/03_CLOUD_RUN_DEPLOYMENT_WINDOWS.md.
8. Keep fallback mode working even if Firestore/Gemini are not configured.
9. Produce screenshots/evidence notes for submission.

Safety:
- Do not delete files outside this folder.
- Do not expose GEMINI_API_KEY.
- Do not require Node/npm.
```
