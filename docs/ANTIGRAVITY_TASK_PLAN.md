# Antigravity Task Plan

## 1. Current Architecture Summary
- **Backend:** Python FastAPI serving API endpoints (`/api/diagnose/start`, `/api/diagnose/final`, `/api/verify`).
- **Frontend:** Vanilla HTML/JS/CSS served via Jinja2 templates (`app/templates/index.html`) and static files (`app/static/`). No Node.js or npm is used.
- **AI Integration:** Google Gemini API accessed via `app/gemini.py`.
- **Database/Storage:** Firestore for session storage with an in-memory fallback (`app/store.py`).
- **Auth:** Firebase Authentication (`app/auth.py`).
- **Deployment:** Cloud Run via Dockerfile and Google Cloud services.

## 2. Recommended Tasks
1. **Fallback Validation:** Ensure the app runs locally without Gemini or Firestore keys.
2. **Frontend UI/UX:** Refine the interface for the diagnostic questions, blocker reveal, rescue path, and recovery report.
3. **Firestore Integration:** Connect and test Google Cloud Firestore for persistent storage.
4. **Gemini Integration:** Safely integrate the Gemini API key using Secret Manager and test the AI diagnosis logic.
5. **Cloud Run Deployment:** Deploy the application to Cloud Run following the provided documentation (`03_CLOUD_RUN_DEPLOYMENT_WINDOWS.md`).

## 3. Risks & Safest Integration Order
**Risks:**
- Breaking the fallback mode when introducing Gemini/Firestore.
- Accidentally exposing `GEMINI_API_KEY` or other sensitive secrets to the frontend.
- Deployment failures on Cloud Run due to missing environment variables or misconfigured Docker setup.
- Complex frontend states failing because of the lack of a framework (React/Vue) — relying on Vanilla JS requires careful DOM manipulation.

**Safest Integration Order:**
1. **Tester / Product Manager:** Run and verify fallback mode locally to confirm the baseline works.
2. **Frontend Agent:** Polish the UI in fallback mode.
3. **Backend Agent / Google Services Agent:** Configure Firestore and verify persistence.
4. **Backend Agent / Google Services Agent:** Configure Gemini and verify AI features.
5. **Google Services Agent:** Deploy to Cloud Run.

## 4. File Ownership & Agents

### Product Manager
- **Role:** Oversees feature completeness, flow validation, and final submission.
- **Files:** `docs/`, `README.md`, `submission/`

### Backend Agent
- **Role:** Manages the FastAPI application, routing, and AI logic.
- **Files:** 
  - `app/main.py`
  - `app/gemini.py`
  - `app/models.py`
  - `requirements.txt`

### Frontend Agent
- **Role:** Manages the user interface, styling, and client-side logic.
- **Files:**
  - `app/templates/index.html`
  - `app/static/` (CSS/JS files)

### Google Services / DevOps Agent
- **Role:** Handles Firebase Auth, Firestore, Secret Manager, and Cloud Run deployment.
- **Files:**
  - `app/store.py`
  - `app/config.py`
  - `app/auth.py`
  - `Dockerfile`
  - `Procfile`
  - `.gcloudignore`
  - `.env.example`

### Tester Agent
- **Role:** Ensures the app behaves as expected via unit/integration tests and local testing.
- **Files:**
  - `tests/`
  - `pytest.ini`
