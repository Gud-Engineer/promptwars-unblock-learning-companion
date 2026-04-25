# 03 — Cloud Run Deployment on Windows

## 1. Set variables

```powershell
$PROJECT_ID="your-gcp-project-id"
$REGION="asia-south1"
$SERVICE="unblock-learning-companion"

gcloud config set project $PROJECT_ID
```

## 2. Enable APIs

```powershell
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com firestore.googleapis.com secretmanager.googleapis.com
```

## 3. Enable Firestore

Firebase Console or Google Cloud Console:

```text
Firestore Database → Create database → Standard edition / Native mode → choose region
```

Use a region compatible with your project. For India, asia-south1 may be available depending on account/project.

## 4. Deploy fallback-safe app first

```powershell
cd C:\Users\adity\Desktop\PromptWars\MainChallenge\unblock_python_firebase_firestore
pytest -q

gcloud run deploy $SERVICE `
  --source . `
  --region $REGION `
  --allow-unauthenticated `
  --set-env-vars GOOGLE_CLOUD_PROJECT=$PROJECT_ID,ALLOW_DEMO_WITHOUT_AUTH=true,FORCE_FALLBACK=true
```

Open the printed URL.

Check:

```text
https://YOUR_URL/health
```

Expected:

```json
"firestore_enabled": true
```

If Firestore is false on Cloud Run, check APIs and service account permissions.

## 5. Optional Gemini using Secret Manager

Create secret:

```powershell
$GEMINI_KEY="paste-your-key"
printf $GEMINI_KEY | gcloud secrets create GEMINI_API_KEY --data-file=-
```

If secret exists:

```powershell
printf $GEMINI_KEY | gcloud secrets versions add GEMINI_API_KEY --data-file=-
```

Deploy with secret:

```powershell
gcloud run deploy $SERVICE `
  --source . `
  --region $REGION `
  --allow-unauthenticated `
  --update-secrets GEMINI_API_KEY=GEMINI_API_KEY:latest `
  --set-env-vars GOOGLE_CLOUD_PROJECT=$PROJECT_ID,ALLOW_DEMO_WITHOUT_AUTH=true,FORCE_FALLBACK=false,GEMINI_MODEL=gemini-2.5-flash
```

## 6. If Secret Manager permission fails

```powershell
$PROJECT_NUMBER=(gcloud projects describe $PROJECT_ID --format="value(projectNumber)")
$SA="$PROJECT_NUMBER-compute@developer.gserviceaccount.com"
gcloud secrets add-iam-policy-binding GEMINI_API_KEY `
  --member="serviceAccount:$SA" `
  --role="roles/secretmanager.secretAccessor"
```

Then deploy again.
