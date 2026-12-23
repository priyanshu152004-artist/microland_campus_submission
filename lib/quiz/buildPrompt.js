export function buildPrompt({ content, count, difficulty, type }) {
  const optionRule = type === "mcq"
    ? "Each question has exactly 4 different options."
    : 'Each question is a statement with options exactly ["True", "False"].';

  return `Create ${count} ${difficulty} quiz questions using ONLY the notes below.
${optionRule}
First list 3 to 6 topics from the notes. Each question uses one of them.
"sourceQuote" is a short sentence or phrase copied exactly from the notes that proves the answer.
Return only JSON in this shape:
{"topics":["..."],"questions":[{"question":"...","options":["..."],"answerIndex":0,"explanation":"...","topic":"...","sourceQuote":"..."}]}

NOTES:
${content}`;
}
