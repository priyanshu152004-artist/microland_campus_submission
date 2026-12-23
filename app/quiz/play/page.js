"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import QuestionCard from "../../../components/quiz/QuestionCard";
import Timer from "../../../components/quiz/Timer";
import { getQuiz, saveQuiz, saveAttempt, clearQuiz } from "../../../lib/storage";

const SECONDS = 30;

export default function PlayPage() {
  const [quiz, setQuiz] = useState(null);
  const [done, setDone] = useState(false);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    const saved = getQuiz();
    if (saved) {
      // keep the old answers and deadline, so a refresh does not reset the quiz
      setQuiz({ answers: [], deadline: Date.now() + SECONDS * 1000, ...saved });
    }
    setLoaded(true);
  }, []);

  useEffect(() => { if (quiz && !done) saveQuiz(quiz); }, [quiz, done]);

  // selectedIndex is null when time runs out
  function answer(selectedIndex) {
    const q = quiz.questions[quiz.answers.length];
    const timeTaken = Math.min(SECONDS, SECONDS - Math.ceil((quiz.deadline - Date.now()) / 1000));
    const answers = [...quiz.answers, { questionId: q.id, selectedIndex, timeTaken }];

    if (answers.length === quiz.questions.length) {
      const { deadline, ...rest } = quiz;
      saveAttempt({ ...rest, answers, createdAt: new Date().toISOString() });
      clearQuiz();
      setDone(true);
    } else {
      setQuiz({ ...quiz, answers, deadline: Date.now() + SECONDS * 1000 });
    }
  }

  if (done) return <p>Quiz finished and saved. The Results screen (Member 4) goes here.</p>;
  if (!loaded) return <p>Loading...</p>;
  if (!quiz) return <p>No quiz in progress. <Link href="/quiz">Set up a quiz</Link></p>;

  const index = quiz.answers.length;
  return (
    <>
      <p>Question {index + 1} of {quiz.questions.length}</p>
      <Timer deadline={quiz.deadline} onTimeUp={() => answer(null)} />
      {/* key resets the selected option for each new question */}
      <QuestionCard key={index} question={quiz.questions[index]} onNext={answer}
        isLast={index === quiz.questions.length - 1} />
    </>
  );
}
