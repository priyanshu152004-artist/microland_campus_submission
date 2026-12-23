import { buildPrompt } from "../../../lib/quiz/buildPrompt";
import { validateQuiz } from "../../../lib/quiz/validateQuiz";
import { askLLM } from "../../../lib/llm";

export async function POST(request) {
  const { content, count, difficulty, type } = await request.json();

  if (!content?.trim() || count < 5 || count > 10) {
    return Response.json({ error: "Pick a note and 5 to 10 questions." }, { status: 400 });
  }

  let lastError = "";
  // first try + one retry
  for (let attempt = 1; attempt <= 2; attempt++) {
    try {
      const text = await askLLM(buildPrompt({ content, count, difficulty, type }));
      const questions = validateQuiz(text, { content, count, type });
      return Response.json({ questions });
    } catch (e) {
      lastError = e.message;
      console.error(`Quiz attempt ${attempt} failed:`, e.message);
    }
  }
  return Response.json({ error: `Could not create the quiz: ${lastError}` }, { status: 502 });
}
