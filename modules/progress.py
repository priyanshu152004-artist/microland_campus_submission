"""Member 4: Results and Progress Dashboard. Topic scores, trend, weak topics."""
from flask import Blueprint, abort, render_template

import db

bp = Blueprint("progress", __name__)


@bp.get("/results/<int:attempt_id>")
def results(attempt_id):
    db.get_attempt(attempt_id) or abort(404)
    return render_template("placeholder.html", title="Results", owner="Member 4")


@bp.get("/progress")
def dashboard():
    return render_template("placeholder.html", title="Progress", owner="Member 4")
