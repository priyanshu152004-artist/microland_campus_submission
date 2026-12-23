<<<<<<< HEAD
# StudyBuddy: Quiz module

## Run
1. npm install
2. Copy .env.example to .env.local. Add your Gemini API key and a model name from Google AI Studio.
3. npm run dev, then open http://localhost:3000/quiz

## Flow
QuizSetupForm -> api/quiz -> buildPrompt -> llm -> validateQuiz -> quiz/play -> saved attempt

## Shared with teammates
- lib/storage.js (Member 1): replace the demo note with real notes.
- lib/llm.js (Member 2).
- Saved attempt (Members 4 and 5): { id, noteIds, difficulty, createdAt, questions, answers }
=======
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

## LLM wrapper

`llm.py` is the only file that talks to the AI. Modules call
`ask_json(system, prompt, validate)`, where `validate` is their own check.

1. Send the instructions and the note to Gemini, and ask for JSON.
2. Run the module's check on the reply. If it passes, return the data.
3. If it fails, send the reason back and ask once more.
4. If the reply is still bad, or Gemini is slow, down or rate limited, use Groq.
5. If Groq fails too, show a clear message. Nothing is saved and the app keeps running.

## Status

**Done:** Notes Library, storage, LLM wrapper

**Not done:** Study View, Quiz, Results, Progress Dashboard, change request
>>>>>>> 23e84d015d1b3108606cb71f23d061126ca6691b
