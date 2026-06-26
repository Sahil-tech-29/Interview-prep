ROLES = [
    "Software Engineer",
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "Data Scientist",
    "ML Engineer",
    "Product Manager",
    "Data Analyst",
    "DevOps Engineer",
    "UX Designer",
    "Cloud Architect",
    "Cybersecurity Analyst",
    "QA Engineer",
    "Business Analyst",
    "AI/ML Researcher",
]

LEVELS = ["Intern", "Junior", "Mid-level", "Senior", "Lead", "Staff", "Principal"]

QUESTION_TYPES = [
    "behavioural (using the STAR framework)",
    "technical depth",
    "situational / hypothetical",
    "culture fit and values",
    "problem-solving walkthrough",
]


def question_gen_prompt(role, level, q_number, previous_questions, avg_score_so_far):
    pq = "\n".join(f"  {i+1}. {q}" for i, q in enumerate(previous_questions)) or "  None yet."
    difficulty_note = ""
    if avg_score_so_far is not None:
        try:
            avg_score_so_far = float(avg_score_so_far)
        except (ValueError, TypeError):
            avg_score_so_far = None
    if avg_score_so_far is not None:
        if avg_score_so_far >= 8:
            difficulty_note = "The candidate is performing very well — make this question harder and more nuanced."
        elif avg_score_so_far <= 5:
            difficulty_note = "The candidate is struggling — keep this question clear and fair, but still substantive."

    q_type = QUESTION_TYPES[(q_number - 1) % len(QUESTION_TYPES)]
    return f"""You are a senior interviewer at a top-tier tech company hiring for a {role} position at {level} level.
This is question {q_number} of 5. It should be a {q_type} question.
{difficulty_note}

Questions already asked (do NOT repeat or rephrase these):
{pq}

Rules:
- Return ONLY the question text, nothing else — no preamble, no numbering, no quotes.
- The question must be specific, thoughtful, and genuinely useful for evaluating a {level}-level {role}.
- Keep it to 1–3 sentences maximum.
"""


def follow_up_prompt(role, question, answer):
    return f"""You are interviewing a candidate for a {role} role.

Original question: {question}
Candidate's answer: {answer}

Evaluate whether this answer warrants a targeted follow-up to probe something specific.
Follow-up is appropriate if: the answer is vague, lacks a concrete example, skips an important aspect, or contradicts itself.
Follow-up is NOT needed if: the answer is thorough, specific, and directly addresses the question.

Respond with EXACTLY one of:
  FOLLOWUP: <your concise follow-up question — one sentence>
  COMPLETE

Nothing else. No explanation."""


def score_prompt(role, level, question, answer, follow_up, fu_answer):
    full_answer = answer
    if follow_up and fu_answer:
        full_answer += f"\n\n[Follow-up asked: {follow_up}]\n[Follow-up answer: {fu_answer}]"

    return f"""You are scoring an interview answer for a {level}-level {role} position.

Question: {question}
Full answer (including any follow-up): {full_answer}

Score on three dimensions from 1–10:
- clarity: how clearly and concisely the answer is communicated
- depth: technical/professional depth and specificity of the answer
- relevance: how directly and completely it answers the question

Also compute overall = round average of the three scores.
Write 2–3 sentences of actionable feedback: what was good, what could be stronger.

Return ONLY valid JSON with no markdown fences:
{{"clarity": <int>, "depth": <int>, "relevance": <int>, "overall": <int>, "feedback": "<string>"}}"""