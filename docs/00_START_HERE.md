# 00 — Start Here

## Why this scaffold exists

Node/npm is blocked on the machine, so this scaffold removes React/Vite entirely.

It gives us a Python app with Google/Firebase services:

- Cloud Run for deployment
- Firestore for session storage
- Firebase Auth anonymous sign-in from browser, optional
- Firebase Admin token verification, optional
- Gemini API from Python backend, optional
- Secret Manager for Gemini key, optional

## Folder location

Extract into:

```text
PromptWars/MainChallenge
```

Final path:

```text
PromptWars/MainChallenge/unblock_python_firebase_firestore
```

## First success target

```text
Python runs → app visible locally → Cloud Run URL works → Firestore saves sessions
```

Do not start with Gemini. Enable Gemini after the fallback app is deployed.
