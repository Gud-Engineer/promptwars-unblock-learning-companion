from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any

from app.config import get_settings


@dataclass
class StoreResult:
    firestore_enabled: bool
    path: str


class SessionStore:
    def __init__(self) -> None:
        self._memory: dict[str, dict[str, Any]] = {}
        self._client = None
        self._firestore_enabled = False
        self._init_firestore()

    def _init_firestore(self) -> None:
        try:
            from google.cloud import firestore

            settings = get_settings()
            kwargs: dict[str, Any] = {}
            if settings.google_cloud_project:
                kwargs['project'] = settings.google_cloud_project
            if settings.firestore_database and settings.firestore_database != '(default)':
                kwargs['database'] = settings.firestore_database
            self._client = firestore.Client(**kwargs)
            self._firestore_enabled = True
        except Exception as exc:
            print(f'Firestore unavailable. Using memory store. Reason: {exc}')
            self._client = None
            self._firestore_enabled = False

    @property
    def firestore_enabled(self) -> bool:
        return self._firestore_enabled and self._client is not None

    def mode_suffix(self, gemini_enabled: bool) -> str:
        if gemini_enabled and self.firestore_enabled:
            return 'gemini_firestore'
        if gemini_enabled and not self.firestore_enabled:
            return 'gemini_no_firestore'
        if (not gemini_enabled) and self.firestore_enabled:
            return 'fallback_firestore'
        return 'fallback_memory'

    def session_path(self, uid: str, session_id: str) -> str:
        return f'users/{uid}/sessions/{session_id}'

    def save(self, uid: str, session_id: str, data: dict[str, Any]) -> StoreResult:
        now = int(time.time() * 1000)
        path = self.session_path(uid, session_id)
        payload = {**data, 'uid': uid, 'session_id': session_id, 'updated_at': now}
        payload.setdefault('created_at', now)
        if self.firestore_enabled:
            self._client.document(path).set(payload, merge=True)
            return StoreResult(firestore_enabled=True, path=path)
        self._memory[path] = {**self._memory.get(path, {}), **payload}
        return StoreResult(firestore_enabled=False, path=path)

    def get(self, uid: str, session_id: str) -> dict[str, Any] | None:
        path = self.session_path(uid, session_id)
        if self.firestore_enabled:
            snap = self._client.document(path).get()
            return snap.to_dict() if snap.exists else None
        return self._memory.get(path)


store = SessionStore()
