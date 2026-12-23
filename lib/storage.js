// Shared file (Member 1). The demo note is only for testing your module.
const DEMO = [{ id: "demo", title: "Demo: CPU scheduling", content:
  "CPU scheduling decides which ready process runs next. First Come First Served runs processes in arrival order. Shortest Job First picks the process with the smallest burst time. Round Robin gives each process a fixed time quantum. A deadlock needs mutual exclusion, hold and wait, no preemption and circular wait." }];

const read = (key, fallback) => {
  try { return JSON.parse(localStorage.getItem(key)) ?? fallback; }
  catch { return fallback; }
};
const write = (key, value) => localStorage.setItem(key, JSON.stringify(value));

export const getNotes = () => read("notes", DEMO);
export const getQuiz = () => read("currentQuiz", null);
export const saveQuiz = (quiz) => write("currentQuiz", quiz);
export const clearQuiz = () => localStorage.removeItem("currentQuiz");
export const saveAttempt = (attempt) => write("attempts", [...read("attempts", []), attempt]);
