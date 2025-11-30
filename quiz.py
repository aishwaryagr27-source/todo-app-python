import tkinter as tk
import random
import time
import json
from datetime import datetime

# -----------------------------
# ✅ QUIZ DATA
# -----------------------------
QUESTIONS = [
    {"question": "What is the capital of India?",
     "options": ["Mumbai", "Delhi", "Kolkata", "Chennai"],
     "answer": "Delhi",
     "difficulty": "Easy"},

    {"question": "Which planet is the Red Planet?",
     "options": ["Earth", "Mars", "Venus", "Jupiter"],
     "answer": "Mars",
     "difficulty": "Easy"},

    {"question": "H2O is the chemical formula for?",
     "options": ["Oxygen", "Hydrogen", "Water", "Nitrogen"],
     "answer": "Water",
     "difficulty": "Easy"},

    {"question": "5 + 7 = ?",
     "options": ["10", "11", "12", "13"],
     "answer": "12",
     "difficulty": "Medium"},

    {"question": "Who wrote 'Hamlet'?",
     "options": ["Tolstoy", "Mark Twain", "Shakespeare", "Milton"],
     "answer": "Shakespeare",
     "difficulty": "Hard"}
]


# -----------------------------
# ✅ GLOBAL VARIABLES
# -----------------------------
score = 0
current_question_index = 0
selected_questions = []
time_left = 15  # seconds
running = True


# -----------------------------
# ✅ FUNCTIONS
# -----------------------------
def start_quiz(level):
    global selected_questions, current_question_index, score

    score = 0
    current_question_index = 0

    selected_questions = [q for q in QUESTIONS if q["difficulty"] == level]
    random.shuffle(selected_questions)

    difficulty_frame.pack_forget()
    quiz_frame.pack()

    load_question()
    start_timer()


def load_question():
    global time_left
    time_left = 15

    if current_question_index < len(selected_questions):
        q = selected_questions[current_question_index]

        question_label.config(text=f"Q{current_question_index+1}: {q['question']}")
        for i in range(4):
            option_buttons[i].config(
                text=q["options"][i],
                state=tk.NORMAL,
                bg="#ececec"
            )
    else:
        show_result()


def check_answer(i):
    global score, current_question_index

    q = selected_questions[current_question_index]

    if q["options"][i] == q["answer"]:
        score += 1
        option_buttons[i].config(bg="lightgreen")
    else:
        option_buttons[i].config(bg="red")

        # highlight correct answer
        for j in range(4):
            if q["options"][j] == q["answer"]:
                option_buttons[j].config(bg="lightgreen")

    for btn in option_buttons:
        btn.config(state=tk.DISABLED)


def next_question():
    global current_question_index
    current_question_index += 1
    load_question()


def start_timer():
    timer()


def timer():
    global time_left, running
    if not running:
        return

    timer_label.config(text=f"Time Left: {time_left}s")

    if time_left > 0:
        time_left -= 1
        root.after(1000, timer)
    else:
        next_question()


def show_result():
    quiz_frame.pack_forget()
    result_frame.pack()

    score_label.config(text=f"Your Score: {score}/{len(selected_questions)}")

    save_score()


def save_score():
    record = {
        "Score": score,
        "Total": len(selected_questions),
        "Date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    }

    try:
        with open("quiz_scores.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(record)

    with open("quiz_scores.json", "w") as f:
        json.dump(data, f, indent=4)


def restart():
    result_frame.pack_forget()
    difficulty_frame.pack()


# -----------------------------
# ✅ UI
# -----------------------------
root = tk.Tk()
root.title("Advanced Quiz App")
root.geometry("400x500")
root.config(bg="#222831")

# Difficulty Screen
difficulty_frame = tk.Frame(root, bg="#222831")
tk.Label(difficulty_frame, text="Select Difficulty",
         font=("Arial", 20), fg="white", bg="#222831").pack(pady=20)

for lvl in ["Easy", "Medium", "Hard"]:
    tk.Button(difficulty_frame, text=lvl, font=("Arial", 16),
              width=10, command=lambda l=lvl: start_quiz(l)).pack(pady=10)

difficulty_frame.pack()

# Quiz Screen
quiz_frame = tk.Frame(root, bg="#222831")

timer_label = tk.Label(quiz_frame, text="Time Left: 15s",
                       font=("Arial", 16), fg="orange", bg="#222831")
timer_label.pack(pady=10)

question_label = tk.Label(quiz_frame, text="", wraplength=350,
                          font=("Arial", 18), fg="white", bg="#222831")
question_label.pack(pady=20)

option_buttons = []

for i in range(4):
    btn = tk.Button(quiz_frame, text="", font=("Arial", 15),
                    width=18, command=lambda i=i: check_answer(i))
    btn.pack(pady=5)
    option_buttons.append(btn)

tk.Button(quiz_frame, text="Next", font=("Arial", 16),
          command=next_question).pack(pady=20)

# Result Screen
result_frame = tk.Frame(root, bg="#222831")

score_label = tk.Label(result_frame, text="", font=("Arial", 22),
                       fg="lightgreen", bg="#222831")
score_label.pack(pady=20)

tk.Button(result_frame, text="Restart Quiz", font=("Arial", 16),
          command=restart).pack(pady=10)

root.mainloop()