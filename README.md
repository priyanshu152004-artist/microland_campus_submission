# StudyBuddy: AI Revision & Quiz Coach

Team 3, Microland Campus Build Challenge. Add notes, get an AI summary and
flashcards, take an AI-generated quiz, and see which topics need more work.

## Install and run

Needs Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
cp .env.example .env            # Windows: copy .env.example .env
python app.py                   # open http://127.0.0.1:5001
```

Add your LLM keys to `.env`. The three sample notes load on first run.
To check the keys, run `python check_keys.py`. To run the tests, run
`python -m unittest discover tests`.

## Team

| Member | GitHub username | Module owned |
|---|---|---|
| Priyanshu Tiwari | priyanshu152004-artist | Notes Library, storage and LLM wrapper |
| Sowmya | GadheSowmya | Study View |
| Gulshan Kumar | gulshanbabu819 | Quiz Setup and Quiz |
| Aditya Kumar | killingcammand | Results and Progress Dashboard |

## How it works

- **Stack:** Flask, SQLite (`studybuddy.db`), HTML and JavaScript.
- **LLM:** Gemini `gemini-3.1-flash-lite` as primary, Groq `openai/gpt-oss-20b` as backup.
- **Bad AI output:** every reply is validated in code. We retry once per
  provider, then switch to the backup, then show a clear message.

## Status

**Done:** Notes Library, storage, LLM wrapper

**Not done:** Study View, Quiz, Results, Progress Dashboard, change request
