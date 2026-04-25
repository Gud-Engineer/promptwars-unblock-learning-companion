from __future__ import annotations

import time
import uuid
from typing import Any

from fastapi import Depends, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.auth import get_current_uid
from app.config import get_settings
from app.gemini import gemini_enabled, generate_final, generate_questions, generate_verify
from app.models import (
    DiagnosticStartResponse,
    FinalDiagnosisRequest,
    StucknessRequest,
    VerifyRequest,
)
from app.store import store

settings = get_settings()

app = FastAPI(
    title='Unblock Python Firebase Firestore',
    description='Diagnosis-first learning companion using Python, Firebase Auth, Firestore, Gemini, and Cloud Run.',
    version='1.0.0',
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=False,
    allow_methods=['GET', 'POST'],
    allow_headers=['*'],
)

app.mount('/static', StaticFiles(directory='app/static'), name='static')
templates = Jinja2Templates(directory='app/templates')


def current_mode() -> str:
    return store.mode_suffix(gemini_enabled())


@app.get('/', response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        'index.html',
        {
            'request': request,
            'firebase_config': settings.firebase_client_config,
            'firebase_configured': settings.firebase_client_configured,
        },
    )


@app.get('/health')
def health() -> dict[str, Any]:
    return {
        'status': 'ok',
        'app': 'Unblock',
        'firestore_enabled': store.firestore_enabled,
        'gemini_enabled': gemini_enabled(),
        'firebase_client_configured': settings.firebase_client_configured,
        'mode': current_mode(),
    }


@app.post('/api/diagnose/start', response_model=DiagnosticStartResponse)
def start(payload: StucknessRequest, uid: str = Depends(get_current_uid)) -> DiagnosticStartResponse:
    session_id = f'session_{int(time.time() * 1000)}_{uuid.uuid4().hex[:8]}'
    questions = generate_questions(payload.subject, payload.stuck_text)
    mode = current_mode()
    store.save(
        uid,
        session_id,
        {
            'status': 'diagnostic_started',
            'subject': payload.subject,
            'stuck_text': payload.stuck_text,
            'learner_level': payload.learner_level,
            'goal': payload.goal,
            'language_mode': payload.language_mode,
            'questions': [q.model_dump() for q in questions],
            'mode': mode,
        },
    )
    return DiagnosticStartResponse(
        session_id=session_id,
        uid=uid,
        assistant_message='Good. We will diagnose the exact blocker before teaching. Answer honestly — this is not grading.',
        questions=questions,
        mode=mode,  # type: ignore[arg-type]
    )


@app.post('/api/diagnose/final')
def final(payload: FinalDiagnosisRequest, uid: str = Depends(get_current_uid)):
    mode = current_mode()
    answer_data = [a.model_dump() for a in payload.answers]
    result = generate_final(payload.session_id, payload.subject, payload.stuck_text, answer_data, mode)
    store.save(
        uid,
        payload.session_id,
        {
            'status': 'diagnosed',
            'answers': answer_data,
            'diagnosis': result.model_dump(),
            'mode': mode,
        },
    )
    return result


@app.post('/api/verify')
def verify(payload: VerifyRequest, uid: str = Depends(get_current_uid)):
    mode = current_mode()
    result = generate_verify(payload.session_id, payload.selected_answer, payload.correct_answer, mode)
    store.save(
        uid,
        payload.session_id,
        {
            'status': 'completed',
            'verification': payload.model_dump(),
            'recovery': result.model_dump(),
            'mode': mode,
        },
    )
    return result


@app.get('/api/sessions/{session_id}')
def get_session(session_id: str, uid: str = Depends(get_current_uid)):
    data = store.get(uid, session_id)
    if not data:
        return JSONResponse(status_code=404, content={'detail': 'Session not found'})
    return data
