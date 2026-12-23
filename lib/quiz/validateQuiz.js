// ignore markdown symbols, capitals and extra spaces when comparing text
const clean = (s) => String(s).toLowerCase().replace(/[*_`#>]/g, "").replace(/\s+/g, " ").trim();
const isText = (s) => typeof s === "string" && s.trim() !== "";

// returns the questions if everything is correct, otherwise throws an error
export function validateQuiz(text, { content, count, type }) {
  let data;
  try {
    data = JSON.parse(text);
  } catch {
    throw new Error("The AI reply was not valid JSON.");
  }

  const { topics, questions } = data || {};
  if (!Array.isArray(topics) || !Array.isArray(questions)) throw new Error("Topics or questions are missing.");
  if (questions.length !== count) throw new Error(`Expected ${count} questions.`);

  const optionCount = type === "mcq" ? 4 : 2;

  return questions.map((q, i) => {
    const fail = (why) => { throw new Error(`Question ${i + 1}: ${why}`); };

    if (!isText(q?.question) || !isText(q.explanation)) fail("text is missing.");
    if (!Array.isArray(q.options) || q.options.length !== optionCount || !q.options.every(isText)) fail("wrong options.");
    if (new Set(q.options.map(clean)).size !== optionCount) fail("repeated options.");
    if (type === "truefalse" && q.options.join() !== "True,False") fail("options must be True, False.");
    if (!Number.isInteger(q.answerIndex) || q.answerIndex < 0 || q.answerIndex >= optionCount) fail("bad answer.");
    if (!topics.includes(q.topic)) fail("unknown topic.");
    if (!isText(q.sourceQuote) || !clean(content).includes(clean(q.sourceQuote))) fail("quote not found in notes.");

    return { ...q, id: `q${i + 1}`, type };
  });
}
