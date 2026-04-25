from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    res = client.get('/health')
    assert res.status_code == 200
    assert res.json()['status'] == 'ok'


def test_start_diagnosis():
    res = client.post('/api/diagnose/start', json={
        'subject': 'Programming',
        'stuck_text': 'I watched recursion videos but freeze when writing code.',
        'learner_level': 'beginner',
        'goal': 'interview_prep',
        'language_mode': 'simple_english',
    })
    assert res.status_code == 200
    data = res.json()
    assert data['session_id']
    assert len(data['questions']) >= 3


def test_final_and_verify():
    start = client.post('/api/diagnose/start', json={
        'subject': 'Programming',
        'stuck_text': 'I watched recursion videos but freeze when writing code.',
    }).json()
    answers = [
        {'question_id': q['id'], 'question': q['question'], 'answer': q['options'][0]}
        for q in start['questions']
    ]
    final = client.post('/api/diagnose/final', json={
        'session_id': start['session_id'],
        'subject': 'Programming',
        'stuck_text': 'I watched recursion videos but freeze when writing code.',
        'learner_level': 'beginner',
        'goal': 'interview_prep',
        'language_mode': 'simple_english',
        'answers': answers,
    })
    assert final.status_code == 200
    payload = final.json()
    verify = client.post('/api/verify', json={
        'session_id': start['session_id'],
        'selected_answer': payload['verification_question']['correct_answer'],
        'correct_answer': payload['verification_question']['correct_answer'],
    })
    assert verify.status_code == 200
    assert verify.json()['after_understanding'] >= verify.json()['before_understanding']
