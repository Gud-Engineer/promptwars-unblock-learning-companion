let firebaseAuth = null;
let firebaseUser = null;
let sessionId = null;
let intake = null;
let questions = [];
let answers = [];
let diagnosis = null;
let selectedVerification = '';

const $ = (id) => document.getElementById(id);
const screens = ['screenStart','screenQuestions','screenDiagnosis','screenRescue','screenRecovery'];
const steps = ['stepStart','stepQuestions','stepDiagnosis','stepRescue','stepRecovery'];

function show(id){
  screens.forEach((s, i)=>{
    $(s).classList.toggle('active', s===id);
    if(s === id) {
      steps.forEach((stepId, idx) => {
        const stepEl = $(stepId);
        if(stepEl) {
          stepEl.classList.toggle('active', idx <= i);
        }
      });
    }
  });
  $('main').focus();
}

function toast(msg){
  $('toast').textContent = msg;
  $('toast').classList.remove('hidden');
  setTimeout(()=>$('toast').classList.add('hidden'), 4300);
}

function showError(errId, msg) {
  const el = $(errId);
  if(!el) return;
  if(msg) {
    el.textContent = msg;
    el.classList.remove('hidden');
  } else {
    el.classList.add('hidden');
  }
}

function setBtnLoading(btnId, isLoading) {
  const btn = $(btnId);
  if(!btn) return;
  btn.disabled = isLoading;
  const text = btn.querySelector('.btn-text');
  const loader = btn.querySelector('.btn-loader');
  if(text && loader) {
    if(isLoading) {
      text.classList.add('hidden');
      loader.classList.remove('hidden');
    } else {
      text.classList.remove('hidden');
      loader.classList.add('hidden');
    }
  }
}

function escapeHtml(value){
  return String(value).replace(/[&<>'"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]));
}

async function authHeader(){
  if (!firebaseUser) return {};
  try {
    const token = await firebaseUser.getIdToken();
    return { Authorization: `Bearer ${token}` };
  } catch { return {}; }
}

async function api(path, body){
  const headers = { 'Content-Type': 'application/json', ...(await authHeader()) };
  const res = await fetch(path, { method:'POST', headers, body: JSON.stringify(body) });
  if(!res.ok) throw new Error(await res.text());
  return res.json();
}

async function initFirebase(){
  if(!window.UNBLOCK_FIREBASE_CONFIGURED){
    $('modeBadge').textContent = 'Firebase browser auth not configured';
    return;
  }
  try{
    const { initializeApp } = await import('https://www.gstatic.com/firebasejs/10.14.1/firebase-app.js');
    const { getAuth, signInAnonymously, onAuthStateChanged } = await import('https://www.gstatic.com/firebasejs/10.14.1/firebase-auth.js');
    const app = initializeApp(window.UNBLOCK_FIREBASE_CONFIG);
    firebaseAuth = getAuth(app);
    onAuthStateChanged(firebaseAuth, (user)=>{ firebaseUser = user; });
    const result = await signInAnonymously(firebaseAuth);
    firebaseUser = result.user;
    toast('Anonymous Firebase Auth active. Sessions can be saved to Firestore.');
  }catch(err){
    console.warn(err);
    $('modeBadge').textContent = 'Firebase auth failed · demo mode';
  }
}

async function health(){
  try{
    const res = await fetch('/health');
    const data = await res.json();
    $('modeBadge').textContent = `${data.mode} · firestore=${data.firestore_enabled ? 'on' : 'off'}`;
  }catch{ $('modeBadge').textContent = 'health unavailable'; }
}

function getIntake(){
  return {
    subject: $('subject').value,
    learner_level: $('level').value,
    goal: $('goal').value,
    language_mode: 'simple_english',
    stuck_text: $('stuckText').value.trim(),
  };
}

function renderQuestions(data){
  sessionId = data.session_id;
  questions = data.questions;
  answers = [];
  $('assistantMessage').textContent = data.assistant_message;
  const area = $('questionsArea');
  area.innerHTML = '';
  questions.forEach((q, idx)=>{
    const card = document.createElement('article');
    card.className = 'question';
    card.innerHTML = `<h3>${idx+1}. ${escapeHtml(q.question)}</h3><div class="options" role="radiogroup" aria-label="${escapeHtml(q.question)}"></div><p class="purpose">Why we ask: ${escapeHtml(q.purpose)}</p>`;
    const optWrap = card.querySelector('.options');
    q.options.forEach((opt)=>{
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'option';
      btn.textContent = opt;
      btn.addEventListener('click', ()=>{
        card.querySelectorAll('.option').forEach(b=>b.classList.remove('selected'));
        btn.classList.add('selected');
        answers = answers.filter(a=>a.question_id !== q.id);
        answers.push({ question_id:q.id, question:q.question, answer:opt });
        $('revealBtn').disabled = answers.length < questions.length;
      });
      optWrap.appendChild(btn);
    });
    area.appendChild(card);
  });
}

function renderDiagnosis(data){
  diagnosis = data;
  $('diagnosisCard').innerHTML = `
    <span class="pill">${escapeHtml(data.blocker.type.replaceAll('_',' '))} · ${data.blocker.confidence}% confidence</span>
    <div class="diagnosis-title">${escapeHtml(data.blocker.name)}</div>
    <p>${escapeHtml(data.blocker.description)}</p>
    <div class="signals">
      <div class="signal"><strong>${data.signals.understanding}%</strong><small>Understanding</small></div>
      <div class="signal"><strong>${escapeHtml(data.signals.pace)}</strong><small>Pace signal</small></div>
      <div class="signal"><strong>${data.signals.confidence}%</strong><small>Confidence</small></div>
    </div>
    <p><strong>Support:</strong> ${escapeHtml(data.supportive_message)}</p>
    <p><strong>Saved session:</strong> ${escapeHtml(data.session_id)}</p>`;
  const list = $('rescueList');
  list.innerHTML = '';
  data.rescue_path.forEach((step, idx)=>{
    const li = document.createElement('li');
    li.innerHTML = `<div class="num">${idx+1}</div><div><h3>${escapeHtml(step.title)} · ${step.duration_minutes} min</h3><p>${escapeHtml(step.explanation)}</p><p><strong>Activity:</strong> ${escapeHtml(step.activity)}</p></div>`;
    list.appendChild(li);
  });
  $('verifyLegend').textContent = data.verification_question.question;
  const opts = $('verifyOptions');
  opts.innerHTML = '';
  selectedVerification = '';
  data.verification_question.options.forEach((opt)=>{
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'option';
    btn.textContent = opt;
    btn.addEventListener('click', ()=>{
      opts.querySelectorAll('.option').forEach(b=>b.classList.remove('selected'));
      btn.classList.add('selected');
      selectedVerification = opt;
    });
    opts.appendChild(btn);
  });
}

$('startForm').addEventListener('submit', async (event)=>{
  event.preventDefault();
  showError('startError', null);
  intake = getIntake();
  if(intake.stuck_text.length < 10){ showError('startError', 'Please describe where you are stuck in more detail.'); return; }
  try{
    setBtnLoading('startBtn', true);
    const data = await api('/api/diagnose/start', intake);
    renderQuestions(data);
    show('screenQuestions');
    health();
  }catch(err){ 
    console.error(err); 
    showError('startError', 'Start failed. Check server logs.');
  } finally {
    setBtnLoading('startBtn', false);
  }
});

$('revealBtn').addEventListener('click', async ()=>{
  try{
    setBtnLoading('revealBtn', true);
    const data = await api('/api/diagnose/final', { ...intake, session_id:sessionId, answers });
    renderDiagnosis(data);
    show('screenDiagnosis');
    health();
  }catch(err){ 
    console.error(err); 
    toast('Diagnosis failed. Check server logs.'); 
  } finally {
    setBtnLoading('revealBtn', false);
  }
});

$('verifyForm').addEventListener('submit', async (event)=>{
  event.preventDefault();
  showError('verifyError', null);
  if(!selectedVerification){ showError('verifyError', 'Please select an answer first.'); return; }
  try{
    setBtnLoading('verifyBtn', true);
    const data = await api('/api/verify', { session_id:sessionId, selected_answer:selectedVerification, correct_answer:diagnosis.verification_question.correct_answer });
    $('recoveryCard').innerHTML = `<h3>${data.passed ? 'Blocker clearing.' : 'Almost there.'}</h3><div class="signals"><div class="signal"><strong>${data.before_understanding}% → ${data.after_understanding}%</strong><small>Understanding</small></div><div class="signal"><strong>${data.before_confidence}% → ${data.after_confidence}%</strong><small>Confidence</small></div><div class="signal"><strong>${data.mode}</strong><small>Mode</small></div></div><p>${escapeHtml(data.feedback)}</p><p><strong>Next step:</strong> ${escapeHtml(data.next_step)}</p>`;
    show('screenRecovery');
    health();
  }catch(err){ 
    console.error(err); 
    showError('verifyError', 'Verification failed.'); 
  } finally {
    setBtnLoading('verifyBtn', false);
  }
});

$('backStart').addEventListener('click', ()=>show('screenStart'));
$('restartBtn').addEventListener('click', ()=>location.reload());
$('rescueBtn').addEventListener('click', ()=>show('screenRescue'));
$('finishBtn')?.addEventListener('click', ()=>location.reload());

initFirebase();
health();
