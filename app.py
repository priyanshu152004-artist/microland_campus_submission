"""StudyBuddy entry point: creates the app and registers each member's module."""
import os
import secrets
from datetime import datetime

from dotenv import load_dotenv

load_dotenv()  # must run before the modules read any settings

from flask import Flask, flash, redirect, render_template, url_for

import db
from llm import LLMError
from modules import notes, progress, quiz, study

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY") or secrets.token_hex(32)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024  # reject requests above 1 MB

for module in (notes, study, quiz, progress):
    app.register_blueprint(module.bp)

db.init_db()


@app.context_processor
def shared_values():
    return {"profile_name": db.get_setting("profile_name", "Student")}


@app.template_filter("nice_date")
def nice_date(value):
    return datetime.fromisoformat(value).strftime("%d %b %Y, %H:%M")


@app.get("/")
def home():
    return redirect(url_for("notes.library"))


@app.errorhandler(LLMError)
def llm_failed(error):
    """Safety net: an LLM problem in any module shows a message, not a crash."""
    return render_template("error.html", message=str(error)), 503


@app.errorhandler(404)
def not_found(_error):
    return render_template("error.html", message="That page or item was not found."), 404


@app.errorhandler(413)
def too_large(_error):
    flash("That upload is too large. The limit is 1 MB.", "error")
    return redirect(url_for("notes.library"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)  # macOS AirPlay often uses port 5000
