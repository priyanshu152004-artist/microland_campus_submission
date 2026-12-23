# Team plan

## Who owns what

| Member | Module | Files you edit |
|---|---|---|
| 1 (leader) | Notes Library, storage, LLM wrapper, integration | `modules/notes.py`, `templates/notes.html`, and the shared files |
| 2 | Study View | `modules/study.py`, `templates/study*.html` |
| 3 | Quiz Setup and Quiz | `modules/quiz.py`, `templates/quiz*.html` |
| 4 | Results and Progress Dashboard | `modules/progress.py`, `templates/results.html`, `templates/progress.html` |

Shared files (`app.py`, `db.py`, `llm.py`, `base.html`, `style.css`,
`requirements.txt`): ask Member 1 before changing them.
Put your own screen's CSS in your template's `{% block head %}`.

## Links between modules

| Address | Owner | Used by |
|---|---|---|
| `/study/<note_id>` | 2 | Notes Library |
| `/quiz/?note_id=<id>` | 3 | Notes Library, Study View |
| `/results/<attempt_id>` | 4 | Quiz, after submitting |
| `/progress` | 4 | Navigation bar |

## Shared question format

```json
{"type": "mcq", "topic": "TCP vs UDP", "question": "...",
 "options": ["A", "B", "C", "D"], "answer": "B",
 "explanation": "...", "source_quote": "exact words from the note"}
```

`true_false` questions have the options `["True", "False"]`. A saved attempt's
`answers` list has the same fields plus `given` (None if unanswered) and
`is_correct`.

## Prompts to start each module

Give your AI tool this file, `db.py`, `llm.py`, `modules/notes.py`,
`templates/notes.html` and `static/style.css` first. Then paste your prompt.
Read every line it writes: you must explain it with the AI closed.

### Member 2: Study View

> Build the Study View in modules/study.py. /study/ lists the notes to choose
> from. /study/<note_id> shows the saved study set, or a Generate button if
> there is none. POST /study/<note_id>/generate calls llm.ask_json and saves
> with db.save_study_set. The JSON has summary (string), key_concepts (list of
> term and explanation) and flashcards (list of front and back). Write
> validate_study_set(data) that raises ValueError unless there is a non-empty
> summary, at least 3 key concepts and at least 8 flashcards with unique,
> non-empty fronts. Tell the LLM to use only the note. Flashcards flip on click
> and by keyboard. Disable the button while generating. On LLMError, flash the
> message and return to the page. Do not edit shared files.

### Member 3: Quiz Setup and Quiz

> Build the quiz in modules/quiz.py. /quiz/ is a form: note (preselected from
> ?note_id=), 5 to 10 questions, difficulty, and type (MCQ, true/false or
> mixed). Check these again on the server. POST /quiz/ calls llm.ask_json,
> saves with db.save_quiz and redirects to /quiz/<quiz_id>. Write
> validate_quiz(data, note, count, quiz_type) that raises ValueError unless:
> there are exactly count questions; no question repeats; types match the
> choice; an MCQ has 4 different options and true/false has exactly True and
> False; answer is one of the options; topic is one of the note's ## headings
> (any non-empty topic if it has none); explanation is not empty; and
> source_quote appears in the note, ignoring case and extra spaces. The quiz
> page shows one question at a time with a countdown timer that submits
> automatically at zero. Do not send answers, explanations or source quotes to
> the browser. On submit, grade on the server with db.save_attempt, using None
> for unanswered questions, and redirect to /results/<attempt_id>. On LLMError,
> flash the message and keep the form choices. Do not edit shared files.

### Member 4: Results and Progress Dashboard

Run `python dev_data.py`, then `STUDYBUDDY_DB=dev.db python app.py`, so you can
start before the quiz is ready.

> Build modules/progress.py. /results/<attempt_id> shows the score, time taken,
> score by topic, and for each question the given answer, correct answer and
> explanation. Write topic_scores(answers) returning correct and total per
> topic; the totals must add up to the attempt's score and total. /progress
> shows attempt history (newest first, linking to results), a score trend line
> chart in percent (oldest to newest), and weak topics. Write
> weak_topics(attempts) that adds up correct and total per topic across all
> attempts and returns topics below 60%, weakest first. Draw the chart as
> inline SVG so it works without internet. Handle zero and one attempt. Do not
> edit shared files.

## Working rules

- Commit from your own account, and push at least every 30 minutes.
- Before each push: `git pull --rebase`, run the app, then `git push`.
- Never commit `.env`. Check `git status` first.
- Save your AI chats. Add your best prompts to `PROMPTS.md` as you go.

## Timeline

| When | What |
|---|---|
| First 15 min | Everyone runs the starter and reads this plan |
| Next 45 min | Build modules with their validation |
| By 12:00 | First full run: note, study, quiz, results, progress |
| 12:15 | Change request: decide together who does what |
| 12:40 | Stop adding features. Final merge, README, PROMPTS.md, slides |
| 12:50 | Fresh clone test, repository public, link submitted |
| 1:00 | Code freeze |

## Demo: bad AI output

Set `LLM_SIMULATE_BAD_OUTPUT=1` in `.env` and restart. Each real reply is cut in
half, so validation rejects it and the app shows its message. Set it back to 0.
