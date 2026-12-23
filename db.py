"""All database access. Other modules call these functions, never raw SQL."""
import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL, subject TEXT NOT NULL,
    content TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS study_sets (
    note_id INTEGER PRIMARY KEY REFERENCES notes(id) ON DELETE CASCADE,
    data TEXT NOT NULL, created_at TEXT NOT NULL
);
-- Quizzes and attempts copy the note title, so history survives a deleted note.
CREATE TABLE IF NOT EXISTS quizzes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    note_id INTEGER REFERENCES notes(id) ON DELETE SET NULL,
    note_title TEXT NOT NULL, difficulty TEXT NOT NULL,
    questions TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    quiz_id INTEGER NOT NULL REFERENCES quizzes(id),
    note_title TEXT NOT NULL, difficulty TEXT NOT NULL,
    score INTEGER NOT NULL, total INTEGER NOT NULL,
    seconds INTEGER NOT NULL, answers TEXT NOT NULL, created_at TEXT NOT NULL
);
"""


@contextmanager
def connect():
    """Open a connection, commit on success, undo on error, always close."""
    conn = sqlite3.connect(os.getenv("STUDYBUDDY_DB") or ROOT / "studybuddy.db")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def _now():
    return datetime.now().isoformat(timespec="seconds")


def _decode(row, json_column):
    """Turn a row into a dict and unpack its JSON column."""
    if row is None:
        return None
    item = dict(row)
    item[json_column] = json.loads(item[json_column])
    return item


def init_db():
    with connect() as conn:
        conn.executescript(SCHEMA)
    # Load the sample notes once, so deleted samples do not come back.
    if get_setting("samples_loaded") is None:
        for path in sorted((ROOT / "sample_notes").glob("*.md")):
            content = path.read_text(encoding="utf-8")
            title = content.splitlines()[0].lstrip("# ").strip()
            add_note(title, title.split(" - ")[0], content)
        set_setting("samples_loaded", "yes")


# --- Settings ---------------------------------------------------------------

def get_setting(key, default=None):
    with connect() as conn:
        row = conn.execute("SELECT value FROM settings WHERE key = ?", (key,)).fetchone()
    return row["value"] if row else default


def set_setting(key, value):
    with connect() as conn:
        conn.execute("INSERT OR REPLACE INTO settings VALUES (?, ?)", (key, value))


# --- Notes ------------------------------------------------------------------

def add_note(title, subject, content):
    with connect() as conn:
        return conn.execute(
            "INSERT INTO notes (title, subject, content, created_at) VALUES (?, ?, ?, ?)",
            (title, subject, content, _now()),
        ).lastrowid


def list_notes():
    with connect() as conn:
        rows = conn.execute("SELECT * FROM notes ORDER BY created_at DESC, id DESC").fetchall()
    return [dict(row) for row in rows]


def get_note(note_id):
    """Return the note as a dict, or None if it does not exist."""
    with connect() as conn:
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
    return dict(row) if row else None


def delete_note(note_id):
    """Delete a note and its flashcards. Past attempts are kept."""
    with connect() as conn:
        return conn.execute("DELETE FROM notes WHERE id = ?", (note_id,)).rowcount > 0


# --- Study sets (summary, key concepts, flashcards) --------------------------

def save_study_set(note_id, data):
    with connect() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO study_sets VALUES (?, ?, ?)",
            (note_id, json.dumps(data), _now()),
        )


def get_study_set(note_id):
    """Return {'note_id', 'data', 'created_at'}, or None if not generated yet."""
    with connect() as conn:
        row = conn.execute("SELECT * FROM study_sets WHERE note_id = ?", (note_id,)).fetchone()
    return _decode(row, "data")


# --- Quizzes ----------------------------------------------------------------

def save_quiz(note, difficulty, questions):
    """Save already validated questions. Returns the quiz id."""
    with connect() as conn:
        return conn.execute(
            "INSERT INTO quizzes (note_id, note_title, difficulty, questions, created_at)"
            " VALUES (?, ?, ?, ?, ?)",
            (note["id"], note["title"], difficulty, json.dumps(questions), _now()),
        ).lastrowid


def get_quiz(quiz_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,)).fetchone()
    return _decode(row, "questions")


# --- Attempts ---------------------------------------------------------------

def save_attempt(quiz, given, seconds):
    """Grade and save one attempt. Returns the attempt id.

    given: one answer per question, in order; None means unanswered.
    Each saved answer is the question plus 'given' and 'is_correct'.
    """
    if len(given) != len(quiz["questions"]):
        raise ValueError("There must be one answer (or None) per question.")
    answers = [
        {**question, "given": answer, "is_correct": answer == question["answer"]}
        for question, answer in zip(quiz["questions"], given)
    ]
    score = sum(answer["is_correct"] for answer in answers)
    with connect() as conn:
        return conn.execute(
            "INSERT INTO attempts (quiz_id, note_title, difficulty, score, total,"
            " seconds, answers, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (quiz["id"], quiz["note_title"], quiz["difficulty"], score, len(answers),
             seconds, json.dumps(answers), _now()),
        ).lastrowid


def get_attempt(attempt_id):
    with connect() as conn:
        row = conn.execute("SELECT * FROM attempts WHERE id = ?", (attempt_id,)).fetchone()
    return _decode(row, "answers")


def list_attempts():
    """All attempts, oldest first (the order a trend chart needs)."""
    with connect() as conn:
        rows = conn.execute("SELECT * FROM attempts ORDER BY id").fetchall()
    return [_decode(row, "answers") for row in rows]
