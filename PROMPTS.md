# Prompts

One section per member: 3 to 5 key prompts, and one AI mistake.

## Priyanshu Tiwari (Notes Library, storage and LLM wrapper)

AI tool used: Claude. It wrote the first version of the code, and I used these
questions to understand the design. Prompts are from my chat, with small typo
fixes.

### Key prompts

1. "Which database have we used?"
   - Learned: SQLite, with five tables (`notes`, `study_sets`, `quizzes`,
     `attempts`, `settings`). All SQL is in `db.py` and uses `?` placeholders.
2. "Is there any other database we can use rather than only SQLite?"
   - Decision: compared PostgreSQL, MySQL, MongoDB and others. Kept SQLite,
     because this is a single-user app and it needs no server.
3. "Describe the LLM wrapper better."
   - Learned: `ask_json` validates each reply, retries once with the reason,
     then moves from Gemini to Groq, then shows a clear message.
4. "Are the other screens going to send the prompt request in JSON format or
   destructured?"
   - Learned: the request is plain text and the reply must be JSON. Each module
     validates that JSON before it is saved or shown.
5. "Explain the full flow of code for my functionality."
   - Learned: form, then `add()`, then `read_note()` and the duplicate check,
     then `db.add_note()`, then a redirect so a refresh does not add it twice.

### Where the AI got it wrong

- **What it did:** The shared button style overrode the browser's `hidden`
  setting, so the quiz showed Previous, Next and Finish on every question.
- **How it was noticed:** In a screenshot from the AI tool's browser test. The
  other automatic tests had passed.
- **How it was fixed:** One rule in `static/style.css` keeps hidden items
  hidden on every screen.

## Sowmya (Study View)

The first version of this code was drafted with Claude. The prompts below are
shortened from the team's module brief in `TEAM_PLAN.md`. They are not from
Sowmya's own chat.

### Module prompts

1. "Build the Study View: list notes, generate a summary, key concepts and at least 8 flashcards with `ask_json`, and save them."
2. "Write `validate_study_set(data)` that rejects an empty summary, fewer than 3 concepts, fewer than 8 flashcards, or repeated fronts."

### Where the AI got it wrong

Not recorded yet.

## Aditya Kumar (Quiz Setup and Quiz)

The first version of this code was drafted with Claude. The prompts below are
shortened from the team's module brief in `TEAM_PLAN.md`. They are not from
Aditya's own chat.

### Module prompts

1. "Build the quiz: 5 to 10 questions, difficulty and type, one question at a time with a countdown timer."
2. "Write `validate_quiz` that rejects wrong counts, repeated questions, answers not in the options, unknown topics, and quotes that are not in the note."

### Where the AI got it wrong

The first quiz version was built in Next.js, so it could not
use our notes or database. We found this when merging and moved it to Flask.

## Gulshan Kumar (Results and Progress Dashboard)

The first version of this code was drafted with Claude. The prompts below are
shortened from the team's module brief in `TEAM_PLAN.md`. They are not from
Gulshan's own chat.

### Module prompts

1. "Build Results and Progress: score, topic scores, explanations, attempt history and a trend chart."
2. "Write `weak_topics(attempts)` that adds up each topic across all attempts and returns those below 60%, weakest first."

### Where the AI got it wrong

The first chart drew the first score label on top of the axis
labels. A screenshot from the AI tool's browser test showed it. An inset now
keeps the points clear of the axis.
