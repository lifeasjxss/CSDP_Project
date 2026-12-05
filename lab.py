import tkinter as tk
from tkinter import messagebox


def say_hello() -> None:
    name = name_entry.get()  # read what the user typed
    messagebox.showinfo("Hello", "Hi " + name)  # show a pop-up


root = tk.Tk()  # the main window
root.title("Group 1: Majors recommendation engine")
tk.Label(root, text="What's your name?").pack(pady=5)
name_entry = tk.Entry(root)  # a box the user types in
name_entry.pack(pady=5)
tk.Button(root, text="Say Hello", command=say_hello).pack(pady=5)
root.mainloop()  # keeps the window open
