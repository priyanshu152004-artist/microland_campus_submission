"use client";
import { useState } from "react";

export default function QuestionCard({ question, onNext, isLast }) {
  const [selected, setSelected] = useState(null);

  return (
    <div>
      <h2>{question.question}</h2>
      {question.options.map((option, i) => (
        <button key={i} className={`option ${selected === i ? "selected" : ""}`}
          onClick={() => setSelected(i)}>
          {option}
        </button>
      ))}
      <button className="primary" disabled={selected === null} onClick={() => onNext(selected)}>
        {isLast ? "Finish quiz" : "Next question"}
      </button>
    </div>
  );
}
