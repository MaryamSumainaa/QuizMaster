"""
QuizMaster - Simple Quiz Game for beginners
Save this file as: quiz_master.py
How to run: python quiz_master.py
"""

import csv
import os
import datetime

QUESTIONS_FILE = "questions.csv"
SCORES_FILE = "scores.csv"

# Ensure files exist and create headers if needed
if not os.path.exists(QUESTIONS_FILE):
    with open(QUESTIONS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        # fields: question, option1, option2, option3, option4, correct_option (1-4)
        writer.writerow(["question", "opt1", "opt2", "opt3", "opt4", "correct"])

if not os.path.exists(SCORES_FILE):
    with open(SCORES_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        # fields: name, score, total, date
        writer.writerow(["name", "score", "total", "date"])


def load_questions():
    """Load questions from questions.csv into a list of dicts."""
    questions = []
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                q = {
                    "question": row["question"],
                    "options": [row["opt1"], row["opt2"], row["opt3"], row["opt4"]],
                    "correct": int(row["correct"])
                }
                questions.append(q)
            except Exception:
                # skip bad rows
                continue
    return questions


def add_question():
    """Add a new multiple-choice question (saved to file)."""
    print("\n--- Add a New Question ---")
    qtext = input("Enter question text: ").strip()
    if not qtext:
        print("Question cannot be empty.")
        return
    options = []
    for i in range(1, 5):
        opt = input(f"Enter option {i}: ").strip()
        if not opt:
            opt = f"Option {i}"
        options.append(opt)
    while True:
        correct = input("Which option number is correct? (1-4): ").strip()
        if correct in ("1", "2", "3", "4"):
            break
        print("Please enter 1, 2, 3 or 4.")
    # append to CSV
    with open(QUESTIONS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([qtext, options[0], options[1], options[2], options[3], correct])
    print("Question added! You can take the quiz now.")


def take_quiz():
    """Run a quiz session for the user."""
    questions = load_questions()
    if not questions:
        print("\nNo questions found. Please add questions first (menu option 1).")
        return

    print("\n--- Take the Quiz ---")
    name = input("Enter your name: ").strip() or "Player"
    # Ask how many questions to attempt
    total_available = len(questions)
    print(f"There are {total_available} questions available.")
    while True:
        try:
            num = int(input(f"How many questions do you want to attempt? (1-{total_available}): ").strip())
            if 1 <= num <= total_available:
                break
        except Exception:
            pass
        print("Please enter a valid number.")

    # For simplicity, pick the first num questions (or you can randomize)
    selected = questions[:num]

    score = 0
    for i, q in enumerate(selected, start=1):
        print(f"\nQ{i}. {q['question']}")
        for idx, opt in enumerate(q["options"], start=1):
            print(f"  {idx}. {opt}")
        while True:
            ans = input("Your answer (1-4): ").strip()
            if ans in ("1", "2", "3", "4"):
                break
            print("Enter 1, 2, 3 or 4.")
        if int(ans) == q["correct"]:
            print("Correct! 😊")
            score += 1
        else:
            correct_text = q["options"][q["correct"] - 1]
            print(f"Wrong. The correct answer was: {q['correct']}. {correct_text}")

    print(f"\n{name}, your score: {score}/{num}")
    save_score(name, score, num)


def save_score(name, score, total):
    """Append the user's score to scores.csv."""
    date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(SCORES_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, str(score), str(total), date_str])
    print("Your score has been saved.")


def view_high_scores():
    """Read and display saved scores (top scores ordering simple)."""
    print("\n--- High Scores ---")
    scores = []
    with open(SCORES_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                sc = int(row["score"])
                tot = int(row["total"])
                pct = (sc / tot) * 100 if tot > 0 else 0
                scores.append((row["name"], sc, tot, pct, row["date"]))
            except Exception:
                continue
    if not scores:
        print("No saved scores yet.")
        return
    # sort by percentage then by score
    scores.sort(key=lambda x: (-x[3], -x[1]))
    print("{:<3} {:<15} {:<6} {:<6} {:<20}".format("No", "Name", "Score", "Pct", "Date"))
    for i, s in enumerate(scores[:10], start=1):
        print("{:<3} {:<15} {:<6} {:<5.1f}% {:<20}".format(i, s[0], f"{s[1]}/{s[2]}", s[3], s[4]))


def load_sample_questions():
    """Load some starter questions if file only has header (helpful first time)."""
    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        reader = list(csv.reader(f))
        if len(reader) > 1:
            return  # has questions already
    sample = [
        ["What is the capital of India?", "Mumbai", "New Delhi", "Kolkata", "Chennai", "2"],
        ["2 + 2 = ?", "3", "4", "5", "6", "2"],
        ["Which is a programming language?", "HTML", "CSS", "Python", "Photoshop", "3"],
        ["Water freezes at ___ °C", "0", "10", "100", "-10", "1"]
    ]
    with open(QUESTIONS_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for row in sample:
            writer.writerow(row)


def main_menu():
    """Main program loop and menu."""
    load_sample_questions()  # ensure some starter content on first run
    while True:
        print("\n=== QuizMaster ===")
        print("1. Add a new question")
        print("2. Take the quiz")
        print("3. View high scores")
        print("4. Show all questions (for teacher/review)")
        print("5. Exit")
        choice = input("Enter choice (1-5): ").strip()
        if choice == "1":
            add_question()
        elif choice == "2":
            take_quiz()
        elif choice == "3":
            view_high_scores()
        elif choice == "4":
            show_all_questions()
        elif choice == "5":
            print("Good luck with your internship — bye!")
            break
        else:
            print("Please enter a number from 1 to 5.")


def show_all_questions():
    """Display all questions stored (for checking & editing manually)."""
    qs = load_questions()
    if not qs:
        print("No questions available.")
        return
    print("\n--- All Questions ---")
    for idx, q in enumerate(qs, start=1):
        print(f"{idx}. {q['question']}")
        for i, o in enumerate(q['options'], start=1):
            mark = "(correct)" if i == q['correct'] else ""
            print(f"    {i}. {o} {mark}")


if __name__ == "__main__":
    main_menu()
