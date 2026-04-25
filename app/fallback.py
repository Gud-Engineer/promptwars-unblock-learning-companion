from __future__ import annotations

from app.models import (
    Blocker,
    BlockerType,
    DiagnosticQuestion,
    FinalDiagnosisResponse,
    PaceSignal,
    RescueStep,
    Signals,
    VerificationQuestion,
    VerifyResponse,
)


def fallback_questions(subject: str) -> list[DiagnosticQuestion]:
    subject_clean = subject or 'this topic'
    return [
        DiagnosticQuestion(
            id='q1',
            question=f'When you face a {subject_clean} problem, where do you freeze first?',
            options=['I do not know where to start', 'I understand theory but cannot apply it', 'I get lost in steps', 'I lose confidence quickly'],
            purpose='Separates starting friction, application gap, sequencing gap, and confidence gap.',
        ),
        DiagnosticQuestion(
            id='q2',
            question='Which line feels closest to your situation?',
            options=['I copied examples but cannot create my own', 'I know definitions but not the mental model', 'I can solve easy questions only', 'I watched content but still feel blank'],
            purpose='Finds whether the blocker is prerequisite, mental model, difficulty jump, or overload.',
        ),
        DiagnosticQuestion(
            id='q3',
            question='What support would help you recover fastest right now?',
            options=['Real-life analogy', 'Tiny worked example', 'Step-by-step visual trace', 'Practice question with hint'],
            purpose='Adapts rescue style to learner pace.',
        ),
    ]


def fallback_final(session_id: str, subject: str, stuck_text: str, mode: str) -> FinalDiagnosisResponse:
    is_recursion = 'recursion' in stuck_text.lower() or 'program' in subject.lower()
    if is_recursion:
        blocker = Blocker(
            name='Function call mechanics and call stack',
            type=BlockerType.prereq_gap,
            description='The learner understands recursion at a surface level but cannot picture how a function pauses, waits, returns, and resumes.',
            confidence=88,
            evidence=['Learner freezes while writing code', 'Learner likely lacks a step-by-step call stack model'],
        )
        rescue = [
            RescueStep(title='Paused movie analogy', duration_minutes=5, explanation='A function call is like pausing one movie, playing another, then returning to the exact paused frame.', activity='Explain which function is paused when A calls B.'),
            RescueStep(title='No-code call stack check', duration_minutes=5, explanation='Before recursion, understand call and return with normal functions.', activity='Mark what is running and what is waiting.'),
            RescueStep(title='Trace countdown(3)', duration_minutes=8, explanation='Use the smallest recursive example to see stacked paused calls.', activity='Write each call on paper and pop them when they return.'),
            RescueStep(title='Verification gate', duration_minutes=2, explanation='Predict the output before running code.', activity='Answer one short prediction question.'),
        ]
        verification = VerificationQuestion(
            question='In countdown(3), what happens when countdown(3) calls countdown(2)?',
            options=['countdown(3) disappears', 'countdown(3) pauses and waits', 'Both run at the exact same time', 'The program restarts'],
            correct_answer='countdown(3) pauses and waits',
        )
    else:
        blocker = Blocker(
            name='Missing mental model behind the concept',
            type=BlockerType.prereq_gap,
            description='The learner has seen the content but lacks the smaller idea needed to apply it independently.',
            confidence=82,
            evidence=['Learner reports effort without clarity', 'Answers suggest application friction'],
        )
        rescue = [
            RescueStep(title='Name the missing idea', duration_minutes=4, explanation='Shrink the problem to the one term or relation that still feels unclear.', activity='Write the one word that feels fuzzy.'),
            RescueStep(title='Use one analogy', duration_minutes=5, explanation='Build intuition before rules.', activity='Explain it through a daily-life comparison.'),
            RescueStep(title='Tiny worked example', duration_minutes=7, explanation='Practice the missing idea on a very small example.', activity='Solve one tiny version with hints.'),
            RescueStep(title='Verification gate', duration_minutes=3, explanation='Confirm transfer to a new tiny case.', activity='Answer one new question without hints.'),
        ]
        verification = VerificationQuestion(
            question='What is the best sign that a concept is truly understood?',
            options=['I can repeat the definition', 'I can apply it to a tiny new case', 'I watched a full video', 'I remember the title'],
            correct_answer='I can apply it to a tiny new case',
        )
    return FinalDiagnosisResponse(
        session_id=session_id,
        blocker=blocker,
        signals=Signals(understanding=38, pace=PaceSignal.slow, confidence=28),
        rescue_path=rescue,
        verification_question=verification,
        supportive_message='You are not weak. The blocker is specific, visible, and fixable.',
        mode=mode,  # type: ignore[arg-type]
    )


def fallback_verify(session_id: str, selected: str, correct: str, mode: str) -> VerifyResponse:
    passed = selected.strip().lower() == correct.strip().lower()
    return VerifyResponse(
        session_id=session_id,
        passed=passed,
        before_understanding=38,
        after_understanding=76 if passed else 56,
        before_confidence=28,
        after_confidence=70 if passed else 48,
        feedback='Good. You moved from passive recognition to active understanding.' if passed else 'Close. Repeat the tiny-example step before moving forward.',
        next_step='Try two similar practice questions.' if passed else 'Redo the rescue path using an even smaller example.',
        mode=mode,  # type: ignore[arg-type]
    )
