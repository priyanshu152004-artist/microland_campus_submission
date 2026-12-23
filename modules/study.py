"""Member 2: Study View. AI summary, key concepts and flip flashcards."""
from flask import Blueprint, abort, render_template

import db

bp = Blueprint("study", __name__, url_prefix="/study")


@bp.get("/")
def choose():
    return render_template("placeholder.html", title="Study", owner="Member 2")


@bp.get("/<int:note_id>")
def view(note_id):
    note = db.get_note(note_id) or abort(404)
    return render_template("placeholder.html", title=f"Study: {note['title']}", owner="Member 2")
