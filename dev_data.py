"""Development only: makes dev.db with a hand-written quiz and two attempts,
so Results and Progress can be built before quiz generation is ready.
The real app uses studybuddy.db and never reads this data.

    python dev_data.py
    STUDYBUDDY_DB=dev.db python app.py
"""
import os
from pathlib import Path

os.environ["STUDYBUDDY_DB"] = "dev.db"
Path("dev.db").unlink(missing_ok=True)

import db

db.init_db()
note = next(n for n in db.list_notes() if n["subject"] == "Computer Networks")


def question(kind, topic, text, options, answer, quote):
    return {"type": kind, "topic": topic, "question": text, "options": options,
            "answer": answer, "explanation": quote, "source_quote": quote}


TF = ["True", "False"]
questions = [
    question("mcq", "TCP vs UDP", "How long is a UDP header?",
             ["8 bytes", "20 bytes", "60 bytes", "32 bits"], "8 bytes", "UDP header: 8 bytes"),
    question("true_false", "TCP vs UDP", "UDP guarantees delivery.", TF, "False",
             "UDP is connectionless with no delivery guarantee"),
    question("mcq", "IP addressing", "How long is an IPv6 address?",
             ["32 bits", "64 bits", "128 bits", "256 bits"], "128 bits", "IPv6 addresses are 128 bits"),
    question("mcq", "Ports and DNS", "Which port does HTTPS use?",
             ["22", "53", "80", "443"], "443", "443 HTTPS"),
    question("true_false", "Ports and DNS", "SSH uses port 22.", TF, "True", "22 SSH"),
]
quiz = db.get_quiz(db.save_quiz(note, "easy", questions))
first = db.save_attempt(quiz, ["20 bytes", "False", "128 bits", "80", None], 95)   # 2/5
second = db.save_attempt(quiz, ["8 bytes", "False", "128 bits", "80", "True"], 70)  # 4/5
print(f"dev.db ready: attempts {first} (2/5) and {second} (4/5)")
