import os
import json
from flask import Flask, request, jsonify, render_template, Response, session, redirect, url_for
from groq import Groq
from dotenv import load_dotenv
from db import (init_db, create_session, save_answer, finalize_session,
                get_session, get_answers, get_all_sessions)
from prompts import question_gen_prompt, follow_up_prompt, score_prompt, ROLES, LEVELS

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-change-me")

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
init_db()

MAX_QUESTIONS = 5
MODEL = "llama-3.1-8b-instant"


# ─── Pages ──────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    recent = get_all_sessions()
    return render_template("index.html", roles=ROLES, levels=LEVELS, recent=recent)


@app.route("/session/<int:session_id>")
def session_view(session_id):
    s = get_session(session_id)
    if not s:
        return redirect(url_for("index"))
    return render_template("session.html", session=s)


@app.route("/report/<int:session_id>")
def report_view(session_id):
    s = get_session(session_id)
    if not s:
        return redirect(url_for("index"))
    answers = get_answers(session_id)
    return render_template("report.html", session=s, answers=answers)


# ─── API ────────────────────────────────────────────────────────────────────

@app.route("/api/session/start", methods=["POST"])
def api_start_session():
    data = request.json
    role = data.get("role", "").strip()
    level = data.get("level", "").strip()
    if not role or not level:
        return jsonify({"error": "Role and level are required"}), 400
    session_id = create_session(role, level)
    return jsonify({"session_id": session_id})


@app.route("/api/question/next", methods=["POST"])
def api_next_question():
    data = request.json
    session_id = data["session_id"]
    q_number = data["q_number"]
    previous = data.get("previous_questions", [])
    role = data["role"]
    level = data["level"]
    avg_so_far = data.get("avg_score_so_far")

    prompt = question_gen_prompt(role, level, q_number, previous, avg_so_far)

    def generate():
        stream = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            stream=True,
            max_tokens=200,
            temperature=0.9,
        )
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            if delta:
                yield delta

    return Response(generate(), mimetype="text/plain")


@app.route("/api/answer/evaluate", methods=["POST"])
def api_evaluate_answer():
    data = request.json
    session_id = data["session_id"]
    q_number = data["q_number"]
    question = data["question"]
    answer = data["answer"]
    role = data["role"]
    level = data["level"]

    # Step 1 — decide if follow-up needed
    fu_resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": follow_up_prompt(role, question, answer)}],
        max_tokens=150,
        temperature=0,
    )
    fu_text = fu_resp.choices[0].message.content.strip()

    if fu_text.upper().startswith("FOLLOWUP:"):
        follow_up_q = fu_text[len("FOLLOWUP:"):].strip()
        return jsonify({"needs_follow_up": True, "follow_up": follow_up_q})

    # Step 2 — score the answer
    return _score_and_save(session_id, q_number, question, answer, None, None, role, level)


@app.route("/api/answer/followup", methods=["POST"])
def api_followup_answer():
    data = request.json
    session_id = data["session_id"]
    q_number = data["q_number"]
    question = data["question"]
    answer = data["answer"]
    follow_up = data["follow_up"]
    fu_answer = data["fu_answer"]
    role = data["role"]
    level = data["level"]
    return _score_and_save(session_id, q_number, question, answer, follow_up, fu_answer, role, level)


def _score_and_save(session_id, q_number, question, answer, follow_up, fu_answer, role, level):
    prompt = score_prompt(role, level, question, answer, follow_up, fu_answer)
    score_resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=400,
        temperature=0,
    )
    raw = score_resp.choices[0].message.content.strip()
    # Strip any accidental markdown fences
    raw = raw.replace("```json", "").replace("```", "").strip()
    scores = json.loads(raw)

    # Force all score fields to int to avoid str vs int comparison errors
    for key in ("clarity", "depth", "relevance", "overall"):
        scores[key] = int(scores[key])

    save_answer(
        session_id, q_number, question, answer,
        follow_up, fu_answer,
        scores["clarity"], scores["depth"], scores["relevance"],
        scores["overall"], scores["feedback"]
    )
    return jsonify({"needs_follow_up": False, "scores": scores})


@app.route("/api/session/finish", methods=["POST"])
def api_finish_session():
    data = request.json
    session_id = data["session_id"]
    avg = finalize_session(session_id)
    return jsonify({"avg_score": avg, "redirect": f"/report/{session_id}"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)