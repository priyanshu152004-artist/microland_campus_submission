# Prompts

One section per member: 3 to 5 key prompts, and one AI mistake.

## Priyanshu Tiwari (Notes Library, storage and LLM wrapper)

AI tool used: Claude. Prompts are from my chat, with small typo fixes.

### Key prompts

1. "We are going to use Python throughout. Let's make the repo first as required."
   - Result: a Flask app with keys in `.env`, protected by `.gitignore`.
2. "We are going to work on the 3rd problem statement, StudyBuddy. We are 4 in
   total." (Sent with the problem statement and data pack.)
   - Result: SQLite storage, one Flask blueprint per member, and an LLM wrapper
     with validation, retry and a backup provider.
3. "Give me the whole split-up in brief so the members can use it in their IDE."
   - Result: clear file ownership and one shared question format.
4. "I have only two hours. Go ahead and build it yourself."
   - Result: the AI wrote the first version of the code.
5. "Explain the full flow of code for my functionality."
   - Result: a walkthrough from the form, to `read_note`, to the database.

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
