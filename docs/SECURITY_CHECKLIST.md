# Security Checklist

> [!CAUTION]
> Ensure all checklist items are verified before completing the final deployment.

- [ ] **GEMINI_API_KEY Security:** The API key must never be committed to source control. It is injected into Cloud Run securely via Google Secret Manager.
- [ ] **Firestore Rules:** Firestore security rules are set to `allow read, write: if false;` since the backend accesses it securely via the Firebase Admin SDK with Service Account credentials.
- [ ] **Environment Variables:** No sensitive keys are hardcoded in the `.env.example` or code.
- [ ] **IAM Permissions:** The Cloud Run default compute service account has minimal required permissions (Secret Accessor, Datastore User/Owner for Firestore).
- [ ] **Fallback Mode Integrity:** `FORCE_FALLBACK=false` ensures the app gracefully handles missing credentials by dropping to memory mode instead of crashing.
- [ ] **Auth Token Validation:** Backend correctly verifies the Firebase JWT token in `auth.py`. Invalid tokens default to `demo-user` instead of granting elevated access.
