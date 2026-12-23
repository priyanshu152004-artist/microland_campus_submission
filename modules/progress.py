"""Member 4: Results and Progress Dashboard. Topic scores, trend, weak topics."""
from flask import Blueprint, abort, render_template

import db

bp = Blueprint("progress", __name__)

WEAK_BELOW = 60  # percent
CHART_WIDTH, CHART_HEIGHT, PADDING = 640, 220, 36
INSET = 28  # keeps the first point clear of the axis labels


def percent(correct, total):
    return round(100 * correct / total) if total else 0


def topic_scores(answers):
    """Return {topic: {'correct', 'total', 'percent'}}.

    Each answer adds 1 to exactly one topic, so the topics always add up to
    the overall score and total.
    """
    scores = {}
    for answer in answers:
        topic = scores.setdefault(answer["topic"], {"correct": 0, "total": 0})
        topic["total"] += 1
        topic["correct"] += answer["is_correct"]  # True counts as 1
    for topic in scores.values():
        topic["percent"] = percent(topic["correct"], topic["total"])
    return scores


def weak_topics(attempts):
    """Topics below WEAK_BELOW percent across all attempts, weakest first."""
    every_answer = [answer for attempt in attempts for answer in attempt["answers"]]
    weak = [
        {"topic": name, **score} for name, score in topic_scores(every_answer).items()
        # Compare exact numbers: 59.6% must not round up to 60 and be missed.
        if 100 * score["correct"] < WEAK_BELOW * score["total"]
    ]
    return sorted(weak, key=lambda item: item["correct"] / item["total"])


def chart_points(attempts):
    """Turn attempts (oldest first) into x, y positions for the SVG chart."""
    width = CHART_WIDTH - 2 * (PADDING + INSET)
    height = CHART_HEIGHT - 2 * PADDING
    step = width / max(len(attempts) - 1, 1)
    points = []
    for index, attempt in enumerate(attempts):
        value = percent(attempt["score"], attempt["total"])
        points.append({
            "x": round(PADDING + INSET + index * step, 1),
            "y": round(PADDING + height * (100 - value) / 100, 1),  # SVG y grows down
            "percent": value,
        })
    return points


@bp.get("/results/<int:attempt_id>")
def results(attempt_id):
    attempt = db.get_attempt(attempt_id) or abort(404)
    return render_template(
        "results.html", attempt=attempt, topics=topic_scores(attempt["answers"]),
        percent=percent(attempt["score"], attempt["total"]))


@bp.get("/progress")
def dashboard():
    attempts = db.list_attempts()  # oldest first
    points = chart_points(attempts)
    history = [{**a, "percent": p["percent"]} for a, p in zip(attempts, points)]
    return render_template(
        "progress.html", history=history[::-1], points=points, weak=weak_topics(attempts),
        weak_below=WEAK_BELOW, width=CHART_WIDTH, height=CHART_HEIGHT, padding=PADDING)
