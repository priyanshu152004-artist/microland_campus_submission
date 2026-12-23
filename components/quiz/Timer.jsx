"use client";
import { useEffect, useState } from "react";

export default function Timer({ deadline, onTimeUp }) {
  const [left, setLeft] = useState(null);

  useEffect(() => {
    const id = setInterval(tick, 250);
    function tick() {
      const seconds = Math.max(0, Math.ceil((deadline - Date.now()) / 1000));
      setLeft(seconds);
      if (seconds === 0) {
        clearInterval(id); // call onTimeUp only once
        onTimeUp();
      }
    }
    return () => clearInterval(id);
  }, [deadline]);

  return <p>Time left: {left ?? "..."} s</p>;
}
