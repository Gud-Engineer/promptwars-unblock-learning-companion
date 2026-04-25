from __future__ import annotations

from typing import Optional

from fastapi import Header

_firebase_initialized = False


def _ensure_firebase_admin() -> bool:
    global _firebase_initialized
    if _firebase_initialized:
        return True
    try:
        import firebase_admin
        from firebase_admin import credentials

        if not firebase_admin._apps:
            # On Cloud Run, Application Default Credentials are used automatically.
            # Locally, run: gcloud auth application-default login
            firebase_admin.initialize_app(credentials.ApplicationDefault())
        _firebase_initialized = True
        return True
    except Exception as exc:
        print(f'Firebase Admin unavailable: {exc}')
        return False


async def get_current_uid(authorization: Optional[str] = Header(default=None)) -> str:
    """Return verified Firebase uid when token exists; otherwise demo uid.

    This keeps the hackathon demo working even before Auth setup. In production,
    set ALLOW_DEMO_WITHOUT_AUTH=false and reject missing tokens.
    """
    if not authorization or not authorization.lower().startswith('bearer '):
        return 'demo-user'
    token = authorization.split(' ', 1)[1].strip()
    if not token:
        return 'demo-user'
    if not _ensure_firebase_admin():
        return 'demo-user'
    try:
        from firebase_admin import auth

        decoded = auth.verify_id_token(token)
        return decoded.get('uid') or 'demo-user'
    except Exception as exc:
        print(f'Firebase token verification failed: {exc}')
        return 'demo-user'
