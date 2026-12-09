import choice_loader
import score_loader
import quiz
import scoring_final

import os
import tkinter as tk
from tkinter import messagebox
from assessment import load_assessment
from quiz import run_quiz

CHOICES_FILE = "data/choices.txt" # str
QUESTIONS_FILE = "data/questions.txt" # str

def load_data():
# TODO: returns an Assessment, or None if something is wrong
    with open(CHOICES_FILE, "r") as f:
        if not os.path.exists(CHOICES_FILE):
            messagebox.showerror("Error", f"Could not find the file {CHOICES_FILE}. Check the name and the folder.")
            return None
    if not os.path.exists(QUESTIONS_FILE):
        messagebox.showerror("Error", f"Could not find the file {QUESTIONS_FILE}. Check the name and the folder.")
        return None
    try:
        assessment = load_assessment(CHOICES_FILE, QUESTIONS_FILE)
        return assessment
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return None
pass
def take_quiz_clicked() -> None:
# TODO
    run_quiz(load_data().questions)
    pass



# Build the main window
root = tk.Tk()
root.title("Recommendation Engine")
tk.Label(root, text="Recommendation Engine", font=("Arial", 16)).pack(pady=10)
#tk.Message(root, text="Welcome to the Recommendation Engine! Please take the quiz to get your recommendations.", width=400).pack(pady=10)
text = tk.Text(root, width=100, height=10, fg="black", bg="white")
text.insert("1.0","Welcome to the Recommendation Engine! Please take the quiz to get your recommendations." )
text.pack()
status_label = tk.Label(root, text="")
status_label.pack(pady=5)
tk.Button(root, text="Take Quiz", width=20, command=take_quiz_clicked).pack(pady=5)
tk.Button(root, text="Quit", width=20, command=root.destroy).pack(pady=5)

#on_click = messagebox.showinfo("Quiz", "Starting the quiz...")

# Check the data once at startup and show the result
starting_data = load_data()
if starting_data is not None:
    status_label.config(text="Ready: " + str(len(starting_data.questions)) + "questions, "+ str(len(starting_data.choices)) + " choices")
root.mainloop()

choices_details = choice_loader.load_choices("data/choices.txt")
questions, scores = score_loader.load_questions_and_scores("data/questions.txt")
answers = quiz.ask_all_questions(questions)
scoring_final.show_results(answers, scores, choices_details)

