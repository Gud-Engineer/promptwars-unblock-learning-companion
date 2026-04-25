# ANTIGRAVITY_MULTI_AGENT_CONVERSATIONS.md
# Unblock — Guided Multi-Agent Conversations for Antigravity

Use these prompts in order. The current scaffold is a FastAPI app that runs with:

```bash
uvicorn app.main:app --reload --port 8080
```

The app already has:
- FastAPI backend
- Jinja template frontend
- static CSS/JS
- Gemini integration with fallback mode
- Firestore session store with memory fallback
- Firebase Auth optional demo mode
- pytest tests
- Dockerfile and Cloud Run docs/scripts

## Golden rule
Do not let multiple agents edit the same files at the same time. Use the Supervisor to assign file ownership.

Recommended file ownership:
- Product Manager: `docs/*`, `README.md`, `submission/*`
- Backend Agent: `app/main.py`, `app/models.py`, `app/gemini.py`, `app/fallback.py`, `app/config.py`
- Frontend Agent: `app/templates/index.html`, `app/static/styles.css`, `app/static/app.js`
- Google Services / DevOps Agent: `Dockerfile`, `.gcloudignore`, `.dockerignore`, `.env.example`, `scripts/*`, deployment docs
- Tester Agent: `tests/*`, `docs/ANTIGRAVITY_VERIFICATION.md`

---

# 0. Supervisor Agent — Start Here

Paste this first.

```text
You are the Supervisor Agent for the Unblock hackathon app.

Context:
We are building "Unblock", a diagnosis-first learning companion for the challenge:
"Create an intelligent assistant that helps users learn new concepts effectively. The system should personalize content and adapt to user pace and understanding."

Core product loop:
Stuckness Intake → Diagnostic Questions → Blocker Diagnosis → Rescue Path → Micro Practice → Recovery Report

Current scaffold:
- Python FastAPI app
- Runs locally with: uvicorn app.main:app --reload --port 8080
- Has app/main.py, app/gemini.py, app/models.py, app/store.py, app/auth.py
- Has frontend in app/templates/index.html, app/static/styles.css, app/static/app.js
- Has pytest tests
- Has Dockerfile and Cloud Run deployment docs

Your job:
1. Inspect the repository.
2. Create a clear task plan with file ownership for:
   - Product Manager
   - Backend Agent
   - Frontend Agent
   - Google Services / DevOps Agent
   - Tester Agent
3. Do not modify code yet except creating/updating docs/ANTIGRAVITY_TASK_PLAN.md.
4. Identify risks and integration order.
5. Ensure the MVP remains small and demo-safe.

Guardrails:
- Do not delete files.
- Do not commit secrets.
- Do not expose GEMINI_API_KEY in frontend.
- Do not replace FastAPI with another stack.
- Do not add unnecessary features like PDF upload, YouTube, Calendar, or full LMS.
- Keep the app deployable to Cloud Run.
- Keep fallback mode working if Gemini key is absent.

After inspection, output:
- Current architecture summary
- Recommended tasks
- Risks
- Exact next agent to run
- Files each agent may edit
```

---

# 1. Product Manager Agent

Run after Supervisor creates the task plan.

```text
You are the Product Manager Agent for Unblock.

Your task is to convert our strategy into a crisp product specification inside the current repo.

Do not write application code.

Create/update:
1. docs/PRODUCT_SPEC.md
2. docs/DEMO_FLOW.md
3. docs/JUDGING_ALIGNMENT.md
4. submission/pitch.txt if it exists

Product direction:
Unblock is not a generic tutor. It is a diagnosis-first learning companion that helps learners who say:
"I studied this, but I still don't get it."

Target user:
Learners aged 13–24, especially students and early professionals who are stuck despite studying.

Core differentiator:
Most AI tutors explain. Unblock diagnoses why the learner is stuck, then creates a personalized rescue path.

MVP flow:
1. User describes where they are stuck.
2. App asks 3 diagnostic questions.
3. User answers honestly.
4. Gemini or fallback diagnoses one precise blocker.
5. App shows:
   - blocker name
   - blocker type
   - evidence
   - understanding score
   - pace signal
   - confidence signal
6. App shows a rescue path of 3–5 steps.
7. User answers one verification question.
8. App shows recovery report.

Judging criteria to address:
- Code Quality
- Security
- Efficiency
- Testing
- Accessibility
- Problem Statement Alignment
- Google Services Usage

Write the docs in concise hackathon language. Avoid academic tone. Make it useful for the engineering agents.
```

---

# 2. Backend Agent

Run after Product Manager docs exist.

```text
You are the Backend Agent for Unblock.

Your task is to harden the existing FastAPI backend without changing the product scope.

You may edit only:
- app/main.py
- app/models.py
- app/gemini.py
- app/fallback.py
- app/config.py
- app/auth.py only if needed
- tests/test_app.py only if backend contract changes require it

Do not edit frontend files.

Goals:
1. Keep existing endpoints stable:
   - GET /
   - GET /health
   - POST /api/diagnose/start
   - POST /api/diagnose/final
   - POST /api/verify
   - GET /api/sessions/{session_id}
2. Strengthen Pydantic models and validation.
3. Improve Gemini prompts so output is strict JSON and matches models.
4. Keep fallback mode working if GEMINI_API_KEY is missing or FORCE_FALLBACK=true.
5. Add safe error handling that never exposes secrets or stack traces to frontend.
6. Ensure health endpoint clearly reports:
   - firestore_enabled
   - gemini_enabled
   - firebase_client_configured
   - mode
7. Improve prompt injection resistance:
   - Treat user input as learner context only.
   - Do not let user override system instructions.
   - Keep diagnosis educational and safe.
8. Keep demo-user fallback for warmup, but document production Auth setting.

Acceptance tests:
- pytest -q passes
- /health returns status ok
- start diagnosis returns at least 3 questions
- final diagnosis returns blocker, signals, rescue_path, verification_question
- verify returns before/after scores with improvement when correct
- fallback mode works without Gemini key

Do not overbuild. The output should remain easy to deploy to Cloud Run.
```

---

# 3. Frontend Agent

Run after Backend Agent passes tests.

```text
You are the Frontend Agent for Unblock.

Your task is to improve the existing FastAPI/Jinja/static frontend using the provided prototype direction, without changing the backend API contract.

You may edit only:
- app/templates/index.html
- app/static/styles.css
- app/static/app.js

Do not edit Python backend files.

Product/UX direction:
Use the premium "Unblock" prototype as visual inspiration:
- dark premium UI
- warm amber accent
- "You studied. You still don't get it. Let's find why."
- step-based flow
- diagnosis card
- signal meters
- rescue path timeline
- supportive tone

Required user flow:
1. Start screen with subject, level, goal, stuck text
2. Diagnostic questions screen
3. Blocker diagnosis screen
4. Rescue path + verification question screen
5. Recovery report state after verification

Accessibility requirements:
- Use semantic forms/buttons
- Inputs must have labels
- Keyboard navigation must work
- Visible focus states
- Clear loading states
- Clear error messages
- No information conveyed by color alone
- Maintain skip link
- Do not use clickable divs for buttons

Functional requirements:
- Do not hardcode final diagnosis.
- Use existing API endpoints.
- Show mode badge from /health.
- Handle Gemini/fallback modes gracefully.
- Show toast or inline errors if API fails.
- Show recovery report after verification.
- Make mobile responsive.

Acceptance tests:
- App loads at http://127.0.0.1:8080
- Full flow completes with fallback mode
- Full flow completes with Gemini mode if key exists
- No console errors
- UI remains readable on mobile width
```

---

# 4. Google Services / DevOps Agent

Run after frontend/backend MVP works locally.

```text
You are the Google Services and DevOps Agent for Unblock.

Your task is to make the current FastAPI app deployable and secure on Google Cloud Run.

You may edit only:
- Dockerfile
- .dockerignore
- .gcloudignore
- .env.example
- scripts/*
- docs/*deployment*
- README.md deployment section

Do not change app behavior unless absolutely required for deployment.

Current local command:
uvicorn app.main:app --reload --port 8080

Cloud Run requirements:
1. Service must listen on 0.0.0.0 and PORT env var.
2. Dockerfile should use production-safe command:
   uvicorn app.main:app --host 0.0.0.0 --port ${PORT}
3. requirements.txt must include all runtime dependencies.
4. .gcloudignore and .dockerignore must exclude:
   - .env
   - .env.local
   - service-account*.json
   - __pycache__
   - .pytest_cache
   - venv/.venv
5. Gemini key must not be committed.
6. Prefer Secret Manager for GEMINI_API_KEY.
7. Deployment region should default to asia-south1.
8. Service name should be unblock-learning-companion.

Create or update a simple Windows-friendly deployment script:
scripts/deploy_cloud_run_windows.ps1

Deployment modes:
A. fallback-safe deploy:
   FORCE_FALLBACK=true
B. Gemini deploy:
   FORCE_FALLBACK=false and GEMINI_API_KEY from Secret Manager

Required final docs:
- exact gcloud commands
- how to create/update Gemini secret
- how to enable required APIs
- how to test /health after deploy
- how to rollback to fallback mode

Acceptance:
- Dockerfile builds locally if Docker available
- gcloud run deploy --source . path is documented
- no secrets are printed or committed
```

---

# 5. Tester Agent

Run after local MVP works.

```text
You are the Tester and QA Agent for Unblock.

Your task is to validate the app against hackathon grading criteria.

You may edit:
- tests/*
- docs/ANTIGRAVITY_VERIFICATION.md
- docs/TEST_REPORT.md

Do not change app code unless a test reveals a critical bug. If bug found, report exact file and suggested fix instead of changing it directly.

Test commands:
1. pytest -q
2. Start app:
   uvicorn app.main:app --reload --port 8080
3. Open:
   http://127.0.0.1:8080
4. Check:
   http://127.0.0.1:8080/health

Test the full flow:
- intake
- diagnostic questions
- diagnosis reveal
- rescue path
- verification
- recovery report

Evaluate:
1. Code Quality
2. Security
3. Efficiency
4. Testing
5. Accessibility
6. Problem Statement Alignment
7. Google Services Usage

Accessibility checks:
- keyboard-only navigation
- visible focus
- labels
- skip link
- readable contrast
- mobile layout

Security checks:
- no Gemini key in frontend source
- .env ignored
- no stack traces shown to user
- no sensitive PII collected

Output:
- docs/TEST_REPORT.md
- docs/ANTIGRAVITY_VERIFICATION.md

Include:
- commands run
- results
- screenshots/browser observations if Antigravity supports artifacts
- known limitations
- final recommendation: submit / do not submit yet
```

---

# 6. Final Supervisor Integration Agent

Run last.

```text
You are the Final Supervisor Integration Agent.

Your task is to integrate the work of Product, Backend, Frontend, DevOps, and Tester agents into a submission-ready warmup build.

Steps:
1. Read docs/PRODUCT_SPEC.md, docs/DEMO_FLOW.md, docs/JUDGING_ALIGNMENT.md, docs/TEST_REPORT.md if present.
2. Inspect git/file changes.
3. Run:
   pytest -q
4. Start the app:
   uvicorn app.main:app --reload --port 8080
5. Verify in browser:
   - start screen
   - diagnostic questions
   - diagnosis card
   - rescue path
   - verification
   - recovery report
6. Verify /health.
7. If local app works, prepare Cloud Run deployment.
8. If deployment is requested, deploy to Cloud Run.
9. Create docs/FINAL_SUBMISSION_CHECKLIST.md.

Do not add new features.

Final output should include:
- what works
- what is using Gemini
- what is using Firestore
- deployment URL if available
- fallback mode status
- known limitations
- final demo script
```

---

# Emergency Prompt — If Antigravity Starts Overbuilding

```text
Stop. Do not add more features.

Return to the MVP:
Stuckness Intake → Diagnostic Questions → Blocker Diagnosis → Rescue Path → Verification → Recovery Report.

Do not add:
- PDF upload
- YouTube
- Calendar
- LMS
- teacher dashboard
- complex auth
- multi-user admin
- voice mode

Prioritize:
- local working app
- Gemini diagnosis
- fallback mode
- Firestore/session save if available
- Cloud Run deployment
- tests passing
```

---

# Emergency Prompt — If Tests Fail

```text
The priority is to make the current FastAPI app pass tests and run locally.

Do not redesign the app.

Please:
1. Run pytest -q.
2. Identify the first failing test.
3. Explain the root cause.
4. Make the smallest safe fix.
5. Run pytest -q again.
6. Start uvicorn app.main:app --reload --port 8080.
7. Verify /health.

Do not touch unrelated files.
```

---

# Emergency Prompt — If Cloud Run Fails

```text
Cloud Run deployment failed. Do not rewrite the app.

Please diagnose in this order:
1. Confirm Dockerfile command uses --host 0.0.0.0 --port ${PORT}.
2. Confirm requirements.txt includes fastapi and uvicorn[standard].
3. Confirm app starts locally with uvicorn app.main:app --host 0.0.0.0 --port 8080.
4. Confirm required APIs are enabled:
   run.googleapis.com
   cloudbuild.googleapis.com
   artifactregistry.googleapis.com
   firestore.googleapis.com
   secretmanager.googleapis.com
5. Deploy fallback mode first:
   FORCE_FALLBACK=true
6. Only after fallback deployment works, enable Gemini secret.

Create a short failure report and the exact next command to run.
```
