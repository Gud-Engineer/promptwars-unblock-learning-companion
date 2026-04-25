# Firebase & Firestore Setup Plan

## 1. Objective
Enable Firestore as the session data store and set up Firebase Authentication (Anonymous) to allow users to use the app seamlessly.

## 2. Setup Steps (Firebase Console)

### Step 2.1: Create Firebase Project
1. Go to the [Firebase Console](https://console.firebase.google.com/).
2. Click **Add project** and select your existing Google Cloud Project.
3. Confirm the "Pay as you go" (Blaze) billing plan if prompted (required for Cloud Run / external APIs).

### Step 2.2: Initialize Firestore
1. Navigate to **Firestore Database** in the left sidebar.
2. Click **Create database**.
3. Choose the **asia-south1** region (matching your Cloud Run deployment).
4. Start in **Production mode** (Security rules will deny all by default initially, which is what we want for direct server-to-server communication).

### Step 2.3: Configure Security Rules
> [!IMPORTANT]
> The backend communicates with Firestore using the Firebase Admin SDK (which bypasses security rules). We do not want to expose the database to public clients.

Set your Firestore rules to:
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if false; // Deny direct client access
    }
  }
}
```

### Step 2.4: Set Up Authentication (Anonymous)
1. Go to **Authentication** > **Sign-in method**.
2. Click **Add new provider** and select **Anonymous**.
3. Enable it and save.

### Step 2.5: Obtain Firebase Client Config
1. Go to Project Settings (Gear icon) > **General**.
2. Scroll down to **Your apps** and click the Web `</>` icon.
3. Register the app (e.g., "Unblock Web").
4. Copy the `firebaseConfig` object values. These will eventually be set in your `.env` file (or Cloud Run environment) if the frontend needs them for browser-side SDK initialization.
