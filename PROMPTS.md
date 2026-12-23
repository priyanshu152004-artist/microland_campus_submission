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

### Key prompts

1.
2.
3.

### Where the AI got it wrong

- **What it did:**
- **How I noticed:**
- **How I fixed it:**

## Gulshan Kumar (Quiz Setup and Quiz)

### Key prompts

1.
2.
3.

### Where the AI got it wrong

- **What it did:**
- **How I noticed:**
- **How I fixed it:**

## Aditya Kumar (Results and Progress Dashboard)

### Key prompts

1.
2.
3.

### Where the AI got it wrong

- **What it did:**
- **How I noticed:**
- **How I fixed it:**
