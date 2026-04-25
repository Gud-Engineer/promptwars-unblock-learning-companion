param(
  [Parameter(Mandatory=$true)][string]$ProjectId,
  [string]$Region = "asia-south1",
  [string]$Service = "unblock-learning-companion"
)

gcloud config set project $ProjectId
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com firestore.googleapis.com secretmanager.googleapis.com
pytest -q
gcloud run deploy $Service `
  --source . `
  --region $Region `
  --allow-unauthenticated `
  --set-env-vars GOOGLE_CLOUD_PROJECT=$ProjectId,ALLOW_DEMO_WITHOUT_AUTH=true,FORCE_FALLBACK=true
