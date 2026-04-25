from __future__ import annotations

import json
import re
from typing import Any

from app.config import get_settings
from app.fallback import fallback_final, fallback_questions, fallback_verify
from app.models import DiagnosticQuestion, FinalDiagnosisResponse, VerifyResponse


def gemini_enabled() -> bool:
    settings = get_settings()
    return bool(settings.gemini_api_key and not settings.force_fallback)


def _extract_json(text: str) -> dict[str, Any]:
    text = (text or '').strip()
    text = re.sub(r'^```(?:json)?', '', text).strip()
    text = re.sub(r'```$', '', text).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if not match:
            raise
        return json.loads(match.group(0))


def _call_gemini_json(prompt: str) -> dict[str, Any]:
    settings = get_settings()
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=settings.gemini_api_key)
    response = client.models.generate_content(
        model=settings.gemini_model,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.35,
            response_mime_type='application/json',
        ),
    )
    return _extract_json(response.text or '{}')


def generate_questions(subject: str, stuck_text: str) -> list[DiagnosticQuestion]:
    if not gemini_enabled():
        return fallback_questions(subject)
    prompt = f'''
You are Unblock, a diagnosis-first learning companion.
Create exactly 3 diagnostic multiple-choice questions for a learner who is stuck despite studying.
Do not teach yet. Your questions should reveal the hidden blocker.

Subject: {subject}
Learner stuckness: {stuck_text}

Return strict JSON only:
{{
  "questions": [
    {{"id":"q1", "question":"...", "options":["...","...","...","..."], "purpose":"..."}}
  ]
}}
Rules:
- Questions must be specific and non-judgmental.
- Each question must have 4 options.
- Include one uncertainty option where useful.
'''.strip()
    try:
        data = _call_gemini_json(prompt)
        questions = [DiagnosticQuestion(**q) for q in data.get('questions', [])]
        return questions[:3] if len(questions) >= 3 else fallback_questions(subject)
    except Exception as exc:
        print(f'Gemini questions failed: {exc}')
        return fallback_questions(subject)


def generate_final(session_id: str, subject: str, stuck_text: str, answers: list[dict[str, Any]], mode: str) -> FinalDiagnosisResponse:
    if not gemini_enabled():
        return fallback_final(session_id, subject, stuck_text, mode)
    prompt = f'''
You are Unblock, a diagnosis-first learning companion.
Analyze the learner's stuck description and answers. Identify one precise blocker and create a short rescue path.

Subject: {subject}
Stuckness: {stuck_text}
Answers: {json.dumps(answers, ensure_ascii=False)}

Return strict JSON only matching this shape:
{{
  "session_id": "{session_id}",
  "blocker": {{"name":"...", "type":"prereq_gap|misconception|confidence_gap|application_gap", "description":"...", "confidence": 0, "evidence":["..."]}},
  "signals": {{"understanding": 0, "pace":"slow|medium|fast", "confidence": 0}},
  "rescue_path": [{{"title":"...", "duration_minutes": 5, "explanation":"...", "activity":"..."}}],
  "verification_question": {{"question":"...", "options":["...","...","...","..."], "correct_answer":"..."}},
  "supportive_message": "...",
  "mode": "{mode}"
}}
Rules:
- Rescue path must be 3-5 steps and total <= 20 minutes.
- Do not dump a chapter. Teach only the missing piece.
- Tone must restore confidence.
'''.strip()
    try:
        data = _call_gemini_json(prompt)
        data['session_id'] = session_id
        data['mode'] = mode
        return FinalDiagnosisResponse(**data)
    except Exception as exc:
        print(f'Gemini final failed: {exc}')
        return fallback_final(session_id, subject, stuck_text, mode)


def generate_verify(session_id: str, selected: str, correct: str, mode: str) -> VerifyResponse:
    if not gemini_enabled():
        return fallback_verify(session_id, selected, correct, mode)
    prompt = f'''
You are Unblock. Evaluate if the selected answer clears the blocker.
Selected answer: {selected}
Correct answer: {correct}
Return strict JSON only:
{{
  "session_id":"{session_id}",
  "passed": true,
  "before_understanding": 38,
  "after_understanding": 75,
  "before_confidence": 28,
  "after_confidence": 68,
  "feedback":"...",
  "next_step":"...",
  "mode":"{mode}"
}}
'''.strip()
    try:
        data = _call_gemini_json(prompt)
        data['session_id'] = session_id
        data['mode'] = mode
        return VerifyResponse(**data)
    except Exception as exc:
        print(f'Gemini verify failed: {exc}')
        return fallback_verify(session_id, selected, correct, mode)
