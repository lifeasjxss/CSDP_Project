import tkinter as tk
from tkinter import messagebox
import quiz
#from results_screen import show_results
# Shared variables (set by open_quiz)
current_assessment = None # Assessment: the loaded quiz data
answers = [] # list of int: the user's answers so far
index = 0 # int: which question we're on (0 = first)
quiz_window = None # tk.Toplevel: the quiz window
counter_label = None # tk.Label: shows "Question 1 of 25"
question_label = None # tk.Label: shows the question text
selected = None # tk.IntVar: the picked answer (0 = nothing picked)
def open_quiz(root: tk.Tk, assessment) -> None:
    global current_assessment, answers, index
    global quiz_window, counter_label, question_label, selected
    current_assessment = assessment
    answers = []
    index = 0
    quiz_window = tk.Toplevel(root)
    quiz_window.title("Quiz")
    counter_label = tk.Label(quiz_window, text="Visible")
    counter_label.pack(pady=5)
    question_label = tk.Label(quiz_window, text="Visible", wraplength=400)
    question_label.pack(pady=10)
    tk.Label(quiz_window, text="1 = Strongly disagree 5 = Strongly agree").pack()
# How the radio buttons work:
# All 5 buttons share ONE IntVar, called selected.
# When the user clicks a button, Tkinter AUTOMATICALLY sets selected to that
# button's value (1-5). You don't write any code for that.
# selected.get() reads the picked number. It's 0 if nothing is picked.
# selected.set(0) clears all 5 buttons, because no button has the value 0.
    selected = tk.IntVar(value=0)
    row = tk.Frame(quiz_window)
    row.pack(pady=5)
    for n in range(1, 6):
        tk.Radiobutton(row, text=str(n), variable=selected,
                    value=n).pack(side="left")
    tk.Button(quiz_window, text="Next", command=next_question).pack(pady=10)
    show_question()
    root.mainloop()

def show_question() -> None:
# TODO
    messagebox.showinfo("this is a placeholder to connect questions")
    pass
def next_question() -> None:
# TODO
    pass

open_quiz(tk.Tk(), quiz.ask_all_questions)