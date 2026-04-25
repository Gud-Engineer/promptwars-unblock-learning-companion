# Product Decision Brief: Unblock

## One-Line Pitch
Unblock is a diagnosis-first learning companion that identifies exactly *why* a learner is stuck and provides a personalized rescue path to get them moving again.

## Problem Reframing
**The Current Gap:** Most AI tutors focus on *explaining* concepts. However, for a student who is already "stuck," more explanations often lead to cognitive overload. They don't need a better explanation; they need to know which specific foundational gap or misconception is blocking their progress.

**The Unblock Approach:** Instead of teaching forward, we diagnose backward. We find the "blocker" and clear it.

## Target Users
- **The "Hit-a-Wall" Learner:** Students who have watched the lectures and read the book but can't solve the practice problems.
- **The Self-Taught Coder:** Learners who are stuck on a specific bug or concept and find generic documentation unhelpful.
- **The Exam Prepper:** Students who keep getting the same type of question wrong but don't know why.

## Core Workflow
1. **The Stuck Signal:** The user provides the topic or problem they are struggling with.
2. **Dynamic Diagnosis:** Unblock asks 3-4 targeted diagnostic questions (powered by Gemini) to probe for misconceptions.
3. **The Reveal:** Unblock identifies the specific "Blocker" (e.g., "You understand loops, but you're missing how list indexing starts at 0").
4. **The Rescue Path:** A concise, 3-step actionable plan to overcome the blocker.
5. **Recovery Verification:** A final check to ensure the "Aha!" moment actually happened.

## MVP Scope
- **AI Diagnosis Engine:** Gemini-powered logic to generate diagnostic questions and identify blockers.
- **Session Persistence:** Firestore storage to track a learner's "Rescue History."
- **Clean Interface:** A distraction-free, supportive UI that focuses on the conversation.
- **Verification Loop:** A simple mechanism to confirm the user is no longer stuck.

## What We Intentionally Avoid
- **Long-form Lectures:** We are not a replacement for textbooks or courses.
- **General Chatbotting:** We don't do homework *for* the user; we find why they can't do it.
- **Gamification Overload:** No badges or streaks—just pure, efficient problem-solving.

## Google Services Story
- **Gemini API:** The "Brain" that performs the pedagogical diagnosis.
- **Cloud Firestore:** The "Memory" that stores user state and learning patterns.
- **Firebase Auth:** Secure entry for personalized learning paths.
- **Cloud Run:** Scalable hosting to ensure the companion is always available.
