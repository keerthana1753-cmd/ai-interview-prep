# utils.py
# ─────────────────────────────────────────────────────────────────────────────
# This file contains helper / utility functions used by app.py.
# Keeping these separate makes app.py cleaner and easier to read.
# ─────────────────────────────────────────────────────────────────────────────

import csv
import os
from datetime import datetime


# ── Constants ────────────────────────────────────────────────────────────────

SAVE_FILE = "interview_answers.csv"   # The CSV file all answers are saved to.

CSV_HEADERS = [
    "Timestamp",
    "Role",
    "Question Number",
    "Question",
    "Answer",
    "Word Count",
]


# ── Core helpers ─────────────────────────────────────────────────────────────

def save_answers_to_csv(role: str, questions: list, answers: list) -> str:
    """
    Saves all answered questions to a CSV file.

    Parameters
    ----------
    role      : The selected job role (e.g. "Software Engineer")
    questions : List of question strings
    answers   : List of answer strings (same length as questions)

    Returns
    -------
    str : The absolute path of the saved CSV file.
    """
    file_exists = os.path.isfile(SAVE_FILE)
    timestamp   = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(SAVE_FILE, mode="a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=CSV_HEADERS)

        # Write header row only the first time the file is created
        if not file_exists:
            writer.writeheader()

        for idx, (question, answer) in enumerate(zip(questions, answers), start=1):
            writer.writerow({
                "Timestamp":       timestamp,
                "Role":            role,
                "Question Number": idx,
                "Question":        question,
                "Answer":          answer.strip(),
                "Word Count":      count_words(answer),
            })

    return os.path.abspath(SAVE_FILE)


def count_words(text: str) -> int:
    """Returns the number of words in a string."""
    if not text or not text.strip():
        return 0
    return len(text.strip().split())


def score_answer(answer: str) -> dict:
    """
    Gives a simple quality score based on the answer length.

    Returns a dict with:
        level   → "Weak" | "Good" | "Strong"
        color   → Streamlit-compatible color string
        tip     → Actionable feedback string
        words   → Word count
    """
    words = count_words(answer)

    if words == 0:
        return {
            "level": "Empty",
            "color": "#6b7280",       # grey
            "tip":   "Please write an answer before submitting.",
            "words": 0,
        }
    elif words < 30:
        return {
            "level": "Weak",
            "color": "#ef4444",       # red
            "tip":   f"Only {words} words — try to elaborate more. Aim for at least 50 words.",
            "words": words,
        }
    elif words < 80:
        return {
            "level": "Good",
            "color": "#f59e0b",       # amber
            "tip":   f"{words} words — decent start! Adding a specific example would make it stronger.",
            "words": words,
        }
    else:
        return {
            "level": "Strong",
            "color": "#22c55e",       # green
            "tip":   f"Great answer! {words} words with good depth.",
            "words": words,
        }


def get_completion_stats(answers: list) -> dict:
    """
    Returns summary statistics about a set of answers.

    Returns a dict with:
        total       → Total questions
        answered    → Questions with a non-empty answer
        unanswered  → Questions with an empty answer
        pct         → Completion percentage (0-100)
    """
    total     = len(answers)
    answered  = sum(1 for a in answers if a.strip())
    pct       = int((answered / total) * 100) if total > 0 else 0

    return {
        "total":      total,
        "answered":   answered,
        "unanswered": total - answered,
        "pct":        pct,
    }
