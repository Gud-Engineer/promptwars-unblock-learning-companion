from __future__ import annotations

import os
from functools import lru_cache
from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = 'Unblock'
    google_cloud_project: str = os.getenv('GOOGLE_CLOUD_PROJECT', '') or os.getenv('GCP_PROJECT', '')
    firestore_database: str = os.getenv('FIRESTORE_DATABASE', '(default)')
    gemini_api_key: str = os.getenv('GEMINI_API_KEY', '')
    gemini_model: str = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')
    allow_demo_without_auth: bool = os.getenv('ALLOW_DEMO_WITHOUT_AUTH', 'true').lower() == 'true'
    force_fallback: bool = os.getenv('FORCE_FALLBACK', 'false').lower() == 'true'

    firebase_api_key: str = os.getenv('FIREBASE_API_KEY', '')
    firebase_auth_domain: str = os.getenv('FIREBASE_AUTH_DOMAIN', '')
    firebase_project_id: str = os.getenv('FIREBASE_PROJECT_ID', '')
    firebase_app_id: str = os.getenv('FIREBASE_APP_ID', '')
    firebase_storage_bucket: str = os.getenv('FIREBASE_STORAGE_BUCKET', '')
    firebase_messaging_sender_id: str = os.getenv('FIREBASE_MESSAGING_SENDER_ID', '')

    @property
    def firebase_client_configured(self) -> bool:
        return bool(self.firebase_api_key and self.firebase_project_id and self.firebase_app_id)

    @property
    def firebase_client_config(self) -> dict[str, str]:
        return {
            'apiKey': self.firebase_api_key,
            'authDomain': self.firebase_auth_domain,
            'projectId': self.firebase_project_id,
            'storageBucket': self.firebase_storage_bucket,
            'messagingSenderId': self.firebase_messaging_sender_id,
            'appId': self.firebase_app_id,
        }


@lru_cache
def get_settings() -> Settings:
    return Settings()
