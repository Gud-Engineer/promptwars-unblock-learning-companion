# 05 — Firestore Data Model

The Python backend writes using Google Cloud Firestore server SDK.

Collection path:

```text
users/{uid}/sessions/{sessionId}
```

Example document:

```json
{
  "uid": "demo-user-or-firebase-uid",
  "session_id": "session_...",
  "subject": "Programming",
  "stuck_text": "I watched recursion videos...",
  "questions": [],
  "answers": [],
  "diagnosis": {},
  "verification": {},
  "recovery": {},
  "status": "completed",
  "mode": "fallback_firestore",
  "created_at": 1710000000000,
  "updated_at": 1710000000000
}
```

Important:
- Because this is a backend server SDK, Firestore Security Rules are not the access control layer.
- Backend controls paths and verifies Firebase ID token when available.
- Cloud Run service account needs Firestore access.
