# Cloud Run Deployment Plan

## 1. Readiness Assessment
- **Status:** **Ready for Cloud Run**
- **PORT Handling:** The `Dockerfile` and `Procfile` correctly configure `uvicorn` to bind to `0.0.0.0` and listen on the port specified by the `PORT` environment variable (defaulting to 8080). This dynamically matches Cloud Run's port injection.
- **Configurations:** App uses `GOOGLE_CLOUD_PROJECT` and Application Default Credentials via `firebase_admin` for seamless Cloud Run authentication without JSON keys. 

## 2. Windows PowerShell Deployment Commands

> [!WARNING]
> Do not execute these until the GCP Project ID is confirmed and Firebase/Firestore is set up.

**Step 2.1: Authentication and Project Setup**
```powershell
# Login to Google Cloud
gcloud auth login

# Set your project ID (Replace YOUR_PROJECT_ID)
$PROJECT_ID = "YOUR_PROJECT_ID"
gcloud config set project $PROJECT_ID
```

**Step 2.2: Enable Required APIs**
```powershell
gcloud services enable run.googleapis.com secretmanager.googleapis.com firestore.googleapis.com
```

**Step 2.3: Secret Manager Setup for GEMINI_API_KEY**
```powershell
# Create the secret
gcloud secrets create GEMINI_API_KEY --replication-policy="automatic"

# Add the secret value (This will prompt for the secret, avoiding command history exposure)
# Type your secret value and press CTRL+Z then Enter on Windows
gcloud secrets versions add GEMINI_API_KEY --data-file=-

# Grant Cloud Run service account access to the secret
$PROJECT_NUMBER = gcloud projects describe $PROJECT_ID --format="value(projectNumber)"
gcloud secrets add-iam-policy-binding GEMINI_API_KEY `
  --member="serviceAccount:${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" `
  --role="roles/secretmanager.secretAccessor"
```

**Step 2.4: Deploy to Cloud Run (asia-south1)**
```powershell
# Deploy command using Secret Manager for the API key
gcloud run deploy unblock-app `
  --source . `
  --region asia-south1 `
  --platform managed `
  --allow-unauthenticated `
  --set-env-vars GOOGLE_CLOUD_PROJECT=$PROJECT_ID,FIRESTORE_DATABASE="(default)" `
  --update-secrets=GEMINI_API_KEY=GEMINI_API_KEY:latest
```
