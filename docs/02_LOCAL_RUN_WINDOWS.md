# 02 — Local Run on Windows

From PowerShell:

```powershell
cd C:\Users\adity\Desktop\PromptWars\MainChallenge\unblock_python_firebase_firestore
python --version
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

Health endpoint:

```text
http://127.0.0.1:8080/health
```

Expected health in fallback:

```json
{
  "status": "ok",
  "firestore_enabled": false,
  "gemini_enabled": false,
  "mode": "fallback_memory"
}
```

That is okay for local demo.
