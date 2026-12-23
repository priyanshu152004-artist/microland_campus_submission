"""Member 3: Quiz Setup and Quiz. AI question generation and validation."""
from flask import Blueprint, render_template

bp = Blueprint("quiz", __name__, url_prefix="/quiz")


@bp.get("/")
def setup():
    # Other pages link here with ?note_id=<id> to preselect a note.
    return render_template("placeholder.html", title="Quiz setup", owner="Member 3")
