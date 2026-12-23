"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { getNotes, saveQuiz } from "../../lib/storage";

export default function QuizSetupForm() {
  const router = useRouter();
  const [notes, setNotes] = useState([]);
  const [noteId, setNoteId] = useState("");
  const [count, setCount] = useState(5);
  const [difficulty, setDifficulty] = useState("medium");
  const [type, setType] = useState("mcq");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // localStorage exists only in the browser, so read it after the page loads
  useEffect(() => {
    const saved = getNotes();
    setNotes(saved);
    setNoteId(saved[0]?.id || "");
  }, []);

  async function startQuiz() {
    setLoading(true);
    setError("");
    try {
      const note = notes.find((n) => n.id === noteId);
      const res = await fetch("/api/quiz", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ content: note.content, count, difficulty, type }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error);
      saveQuiz({ id: Date.now().toString(), noteIds: [noteId], difficulty, questions: data.questions });
      router.push("/quiz/play");
    } catch (e) {
      setError(e.message || "Could not create the quiz. Try again.");
      setLoading(false);
    }
  }

  return (
    <div>
      <label>Note
        <select value={noteId} onChange={(e) => setNoteId(e.target.value)}>
          {notes.map((n) => <option key={n.id} value={n.id}>{n.title}</option>)}
        </select>
      </label>
      <label>Number of questions
        <select value={count} onChange={(e) => setCount(Number(e.target.value))}>
          {[5, 6, 7, 8, 9, 10].map((n) => <option key={n}>{n}</option>)}
        </select>
      </label>
      <label>Difficulty
        <select value={difficulty} onChange={(e) => setDifficulty(e.target.value)}>
          <option value="easy">Easy</option>
          <option value="medium">Medium</option>
          <option value="hard">Hard</option>
        </select>
      </label>
      <label>Question type
        <select value={type} onChange={(e) => setType(e.target.value)}>
          <option value="mcq">Multiple choice</option>
          <option value="truefalse">True or false</option>
        </select>
      </label>
      <button className="primary" onClick={startQuiz} disabled={loading || !noteId}>
        {loading ? "Creating quiz..." : "Start quiz"}
      </button>
      {error && <p className="error">{error}</p>}
    </div>
  );
}
