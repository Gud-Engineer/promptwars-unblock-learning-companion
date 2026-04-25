# Submission Notes: Unblock

## Project Overview
Unblock is a specialized AI learning companion designed to help students overcome specific learning plateaus through a diagnosis-first approach.

## Judging Alignment Table

| Parameter | How We Nailed It |
| :--- | :--- |
| **Problem Statement Alignment** | Directly addresses the "student plateau" problem by focusing on diagnostic gap-filling rather than redundant explanation. |
| **Google Services Usage** | Deep integration: **Gemini** for pedagogical diagnosis, **Firestore** for state, **Cloud Run** for deployment, **Firebase Auth** for users. |
| **Code Quality** | Clean FastAPI backend, modular service architecture (app/gemini.py, app/store.py), and comprehensive fallback logic. |
| **Security** | Secrets managed via environment variables (ready for Secret Manager), secure Firebase Auth integration, and CSRF-aware API design. |
| **Efficiency** | Lightweight vanilla JS frontend reduces load times; targeted AI prompts minimize token usage and latency. |
| **Testing** | Full suite of baseline tests ensuring the app remains functional even if external APIs are throttled or disconnected. |
| **Accessibility** | High-contrast UI, semantic HTML, and a focus on concise, readable content for learners under stress. |

## Implementation Highlights
- **Diagnosis Engine:** Uses structured prompting in Gemini to return a JSON-serialized diagnostic state.
- **Resilient Architecture:** The app detects missing credentials and enters a "Fallback Mode," providing a graceful degraded experience for judges/reviewers even without local `.env` setup.
- **State Management:** Session-based recovery allows users to pick up exactly where they left off in their "Rescue Path."

## Final Pitch
"Don't just explain it again. Unblock it."
Unblock is the missing link in the AI education stack—the tool that tells you *why* you're stuck before it tells you how to fix it.
