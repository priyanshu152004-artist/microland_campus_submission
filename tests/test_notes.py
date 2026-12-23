"""Tests for the Notes Library, storage and LLM error handling.

Run from the project folder: python -m unittest discover tests
Uses a temporary database and never calls a real LLM.
"""
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
_folder = tempfile.TemporaryDirectory()
os.environ["STUDYBUDDY_DB"] = str(Path(_folder.name) / "test.db")

import db
import llm
from app import app

LONG_TEXT = "TCP is reliable and UDP is not. " * 10


class NotesTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.before = len(db.list_notes())

    def add(self, **fields):
        return self.client.post("/notes/", data=fields, content_type="multipart/form-data")

    def assert_rejected(self, response, message):
        self.assertEqual(response.status_code, 400)
        self.assertIn(message, response.get_data(as_text=True))
        self.assertEqual(len(db.list_notes()), self.before)

    def test_sample_notes_are_listed(self):
        page = self.client.get("/notes/").get_data(as_text=True)
        for subject in ("Computer Networks", "DBMS", "Operating Systems"):
            self.assertIn(subject, page)

    def test_pasted_note_is_saved(self):
        self.assertEqual(self.add(title="Pasted", content="Pasted. " + LONG_TEXT).status_code, 302)
        self.assertEqual(db.list_notes()[0]["title"], "Pasted")

    def test_uploaded_file_uses_its_name_as_title(self):
        self.add(file=(io.BytesIO(LONG_TEXT.encode()), "my_notes.txt"))
        self.assertEqual(db.list_notes()[0]["title"], "my notes")

    def test_pdf_is_rejected(self):
        self.assert_rejected(self.add(file=(io.BytesIO(b"x" * 300), "a.pdf")), "Only .md and .txt")

    def test_short_note_is_rejected(self):
        self.assert_rejected(self.add(title="Short", content="too short"), "at least 200")

    def test_same_text_is_rejected_as_duplicate(self):
        db.add_note("Original", "Test", "Duplicate. " + LONG_TEXT)
        self.before += 1
        same_text = "DUPLICATE.   " + LONG_TEXT.upper()  # only case and spaces differ
        self.assert_rejected(self.add(title="Copy", content=same_text), "already have this note")

    def test_deleting_a_note_keeps_past_scores(self):
        note = db.get_note(db.add_note("Temporary", "Test", LONG_TEXT))
        quiz = db.get_quiz(db.save_quiz(note, "easy", [{"answer": "A"}, {"answer": "B"}]))
        attempt_id = db.save_attempt(quiz, ["A", None], 10)
        self.client.post(f"/notes/{note['id']}/delete")
        self.assertIsNone(db.get_note(note["id"]))
        self.assertEqual(db.get_attempt(attempt_id)["score"], 1)


class LLMTest(unittest.TestCase):
    SETTINGS = {f"LLM_{name}_{key}": "test" for name in ("PRIMARY", "BACKUP")
                for key in ("BASE_URL", "API_KEY", "MODEL")}

    def test_bad_json_is_retried(self):
        with patch.dict(os.environ, self.SETTINGS), \
                patch("llm._call", side_effect=["{broken", '{"ok": true}']):
            self.assertEqual(llm.ask_json("s", "p", lambda data: data), {"ok": True})

    def test_repeated_bad_json_gives_a_clear_error(self):
        with patch.dict(os.environ, self.SETTINGS), patch("llm._call", return_value="{broken") as call:
            with self.assertRaisesRegex(llm.LLMError, "could not use"):
                llm.ask_json("s", "p", lambda data: data)
        self.assertEqual(call.call_count, 4)  # 2 tries for each provider


if __name__ == "__main__":
    unittest.main()
