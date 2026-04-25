from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field, field_validator

MAX_TEXT = 1200


def clean_text(value: str) -> str:
    value = (value or '').strip()
    value = value.replace('<', '').replace('>', '')
    return value[:MAX_TEXT]


class PaceSignal(str, Enum):
    slow = 'slow'
    medium = 'medium'
    fast = 'fast'


class BlockerType(str, Enum):
    prereq_gap = 'prereq_gap'
    misconception = 'misconception'
    confidence_gap = 'confidence_gap'
    application_gap = 'application_gap'


class StucknessRequest(BaseModel):
    subject: str = Field(..., min_length=2, max_length=60)
    stuck_text: str = Field(..., min_length=10, max_length=MAX_TEXT)
    learner_level: str = Field('not_sure', max_length=40)
    goal: str = Field('understand_and_apply', max_length=80)
    language_mode: str = Field('simple_english', max_length=40)

    @field_validator('subject', 'stuck_text', 'learner_level', 'goal', 'language_mode')
    @classmethod
    def _clean(cls, value: str) -> str:
        return clean_text(value)


class DiagnosticQuestion(BaseModel):
    id: str
    question: str
    options: list[str] = Field(..., min_length=2, max_length=5)
    purpose: str


class DiagnosticStartResponse(BaseModel):
    session_id: str
    uid: str
    assistant_message: str
    questions: list[DiagnosticQuestion] = Field(..., min_length=3, max_length=4)
    mode: Literal['gemini_firestore', 'gemini_no_firestore', 'fallback_firestore', 'fallback_memory']


class DiagnosticAnswer(BaseModel):
    question_id: str
    question: str
    answer: str

    @field_validator('question', 'answer')
    @classmethod
    def _clean(cls, value: str) -> str:
        return clean_text(value)


class FinalDiagnosisRequest(StucknessRequest):
    session_id: str
    answers: list[DiagnosticAnswer] = Field(..., min_length=1, max_length=6)


class Signals(BaseModel):
    understanding: int = Field(..., ge=0, le=100)
    pace: PaceSignal
    confidence: int = Field(..., ge=0, le=100)


class Blocker(BaseModel):
    name: str
    type: BlockerType
    description: str
    confidence: int = Field(..., ge=0, le=100)
    evidence: list[str] = Field(default_factory=list)


class RescueStep(BaseModel):
    title: str
    duration_minutes: int = Field(..., ge=1, le=20)
    explanation: str
    activity: str


class VerificationQuestion(BaseModel):
    question: str
    options: list[str] = Field(..., min_length=2, max_length=5)
    correct_answer: str


class FinalDiagnosisResponse(BaseModel):
    session_id: str
    blocker: Blocker
    signals: Signals
    rescue_path: list[RescueStep] = Field(..., min_length=3, max_length=5)
    verification_question: VerificationQuestion
    supportive_message: str
    mode: Literal['gemini_firestore', 'gemini_no_firestore', 'fallback_firestore', 'fallback_memory']


class VerifyRequest(BaseModel):
    session_id: str
    selected_answer: str
    correct_answer: str

    @field_validator('selected_answer', 'correct_answer')
    @classmethod
    def _clean(cls, value: str) -> str:
        return clean_text(value)


class VerifyResponse(BaseModel):
    session_id: str
    passed: bool
    before_understanding: int = Field(..., ge=0, le=100)
    after_understanding: int = Field(..., ge=0, le=100)
    before_confidence: int = Field(..., ge=0, le=100)
    after_confidence: int = Field(..., ge=0, le=100)
    feedback: str
    next_step: str
    mode: Literal['gemini_firestore', 'gemini_no_firestore', 'fallback_firestore', 'fallback_memory']
