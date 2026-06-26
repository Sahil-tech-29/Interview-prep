import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "interview.db")


def get_db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    con = get_db()
    con.executescript("""
        CREATE TABLE IF NOT EXISTS sessions (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            role        TEXT    NOT NULL,
            level       TEXT    NOT NULL,
            created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
            completed   INTEGER DEFAULT 0,
            avg_score   REAL
        );

        CREATE TABLE IF NOT EXISTS answers (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id  INTEGER NOT NULL REFERENCES sessions(id),
            q_number    INTEGER NOT NULL,
            question    TEXT    NOT NULL,
            answer      TEXT    NOT NULL,
            follow_up   TEXT,
            fu_answer   TEXT,
            clarity     REAL,
            depth       REAL,
            relevance   REAL,
            overall     REAL,
            feedback    TEXT,
            created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
        );
    """)
    con.commit()
    con.close()


def create_session(role, level):
    con = get_db()
    cur = con.execute(
        "INSERT INTO sessions (role, level) VALUES (?, ?)", (role, level)
    )
    con.commit()
    session_id = cur.lastrowid
    con.close()
    return session_id


def save_answer(session_id, q_number, question, answer, follow_up,
                fu_answer, clarity, depth, relevance, overall, feedback):
    con = get_db()
    con.execute("""
        INSERT INTO answers
            (session_id, q_number, question, answer, follow_up, fu_answer,
             clarity, depth, relevance, overall, feedback)
        VALUES (?,?,?,?,?,?,?,?,?,?,?)
    """, (session_id, q_number, question, answer, follow_up, fu_answer,
          clarity, depth, relevance, overall, feedback))
    con.commit()
    con.close()


def finalize_session(session_id):
    con = get_db()
    rows = con.execute(
        "SELECT overall FROM answers WHERE session_id=?", (session_id,)
    ).fetchall()
    avg = round(sum(r["overall"] for r in rows) / len(rows), 1) if rows else 0
    con.execute(
        "UPDATE sessions SET completed=1, avg_score=? WHERE id=?",
        (avg, session_id)
    )
    con.commit()
    con.close()
    return avg


def get_session(session_id):
    con = get_db()
    row = con.execute("SELECT * FROM sessions WHERE id=?", (session_id,)).fetchone()
    con.close()
    return dict(row) if row else None


def get_answers(session_id):
    con = get_db()
    rows = con.execute(
        "SELECT * FROM answers WHERE session_id=? ORDER BY q_number",
        (session_id,)
    ).fetchall()
    con.close()
    return [dict(r) for r in rows]


def get_all_sessions():
    con = get_db()
    rows = con.execute(
        "SELECT * FROM sessions ORDER BY created_at DESC LIMIT 20"
    ).fetchall()
    con.close()
    return [dict(r) for r in rows]