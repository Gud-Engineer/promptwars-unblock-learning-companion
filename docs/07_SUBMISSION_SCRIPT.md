# 07 — Submission Script

## Pitch

Unblock is a diagnosis-first learning companion. Instead of giving generic explanations, it helps learners who studied but still feel stuck. It asks diagnostic questions, identifies the exact misconception or prerequisite gap, adapts a rescue path using understanding, pace, and confidence signals, and shows recovery through a verification gate.

## Demo flow

1. Open Cloud Run URL.
2. Show prefilled recursion stuckness.
3. Start diagnosis.
4. Answer diagnostic questions.
5. Reveal blocker.
6. Show signals: understanding, pace, confidence.
7. Show rescue path.
8. Answer verification question.
9. Show recovery report.
10. Show `/health` and Firestore saved session if possible.

## Google services line

The app is deployed on Cloud Run, saves learning sessions to Firestore, optionally authenticates users through Firebase Anonymous Auth, and can call Gemini from the Python backend with the key protected by Secret Manager.
