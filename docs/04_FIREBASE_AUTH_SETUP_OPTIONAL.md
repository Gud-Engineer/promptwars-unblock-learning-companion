# 04 — Optional Firebase Browser Auth Setup

This is optional. The backend works with `demo-user` when no Firebase token is sent.

## 1. Firebase Console

Create or open the same Firebase project as your Google Cloud project.

Enable:

```text
Authentication → Sign-in method → Anonymous
```

## 2. Add Web App

Firebase Console → Project settings → Your apps → Web app.

Copy config values.

## 3. Local env values

PowerShell example:

```powershell
$env:FIREBASE_API_KEY="..."
$env:FIREBASE_AUTH_DOMAIN="your-project.firebaseapp.com"
$env:FIREBASE_PROJECT_ID="your-project-id"
$env:FIREBASE_STORAGE_BUCKET="your-project.appspot.com"
$env:FIREBASE_MESSAGING_SENDER_ID="..."
$env:FIREBASE_APP_ID="..."
```

## 4. Cloud Run env values

```powershell
gcloud run services update unblock-learning-companion `
  --region asia-south1 `
  --set-env-vars FIREBASE_API_KEY=...,FIREBASE_AUTH_DOMAIN=...,FIREBASE_PROJECT_ID=...,FIREBASE_STORAGE_BUCKET=...,FIREBASE_MESSAGING_SENDER_ID=...,FIREBASE_APP_ID=...
```

After this, browser signs in anonymously and backend verifies token with Firebase Admin.
