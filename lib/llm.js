// Server only: the API key never reaches the browser
export async function askLLM(prompt) {
  const { LLM_API_KEY, LLM_MODEL } = process.env;
  if (!LLM_API_KEY || !LLM_MODEL) throw new Error("API key or model is not set in .env.local.");

  const res = await fetch(
    `https://generativelanguage.googleapis.com/v1beta/models/${LLM_MODEL}:generateContent`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json", "x-goog-api-key": LLM_API_KEY },
      body: JSON.stringify({
        contents: [{ parts: [{ text: prompt }] }],
        generationConfig: { responseMimeType: "application/json" },
      }),
      signal: AbortSignal.timeout(30000),
    }
  ).catch(() => { throw new Error("The AI service did not respond in time."); });

  if (res.status === 429) throw new Error("Rate limit reached. Wait a minute and try again.");
  if (!res.ok) throw new Error(`AI service error (${res.status}).`);

  const data = await res.json();
  return data.candidates?.[0]?.content?.parts?.[0]?.text || "";
}
