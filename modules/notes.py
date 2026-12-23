"""Member 1: Notes Library. Add (upload or paste), list and delete notes."""
from pathlib import Path

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

import db

bp = Blueprint("notes", __name__, url_prefix="/notes")

ALLOWED_TYPES = {".md", ".txt"}
MIN_CHARS = 200     # shorter notes cannot support 8 flashcards
MAX_CHARS = 20_000  # keeps the prompt inside free-tier token limits


def read_note(form, upload):
    """Return (title, subject, content), or raise ValueError with a clear message."""
    title = form.get("title", "").strip()
    subject = form.get("subject", "").strip() or "General"
    if upload and upload.filename:
        path = Path(upload.filename)
        if path.suffix.lower() not in ALLOWED_TYPES:
            raise ValueError("Only .md and .txt files are supported.")
        try:
            content = upload.read().decode("utf-8-sig")
        except UnicodeDecodeError:
            raise ValueError("That file is not plain text (UTF-8).") from None
        title = title or path.stem.replace("_", " ")
    else:
        content = form.get("content", "")

    content = content.strip()
    if not content:
        raise ValueError("Upload a file or paste some notes.")
    if not title:
        raise ValueError("Give your notes a title.")
    if len(content) < MIN_CHARS:
        raise ValueError(f"Notes need at least {MIN_CHARS} characters to make a quiz.")
    if len(content) > MAX_CHARS:
        raise ValueError(f"Notes can have at most {MAX_CHARS:,} characters.")
    return title[:120], subject[:60], content


@bp.get("/")
def library():
    return render_template("notes.html", notes=db.list_notes(), form={})


@bp.post("/")
def add():
    try:
        title, subject, content = read_note(request.form, request.files.get("file"))
    except ValueError as exc:
        flash(str(exc), "error")
        # Show the page again with what they typed, so nothing is lost.
        return render_template("notes.html", notes=db.list_notes(), form=request.form), 400
    db.add_note(title, subject, content)
    flash(f"Added “{title}”.", "success")
    return redirect(url_for("notes.library"))


@bp.post("/<int:note_id>/delete")
def delete(note_id):
    if not db.delete_note(note_id):
        abort(404)
    flash("Note deleted. Your past quiz scores are kept.", "success")
    return redirect(url_for("notes.library"))


@bp.post("/profile")
def profile():
    name = request.form.get("name", "").strip()[:40]
    if name:
        db.set_setting("profile_name", name)
        flash("Profile name saved.", "success")
    else:
        flash("Enter a name.", "error")
    return redirect(url_for("notes.library"))
