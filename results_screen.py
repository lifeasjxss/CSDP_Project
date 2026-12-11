import tkinter as tk

def show_results(window: tk.Toplevel, assessment, answers: list) -> None:
    for widget in window.winfo_children():
        widget.destroy()

    title_label = tk.Label(window, text="Your Results", font=("Arial", 18, "bold"))
    title_label.pack(pady=(15, 10))

    matches = assessment.top_matches(answers)

    for index, (total, choice) in enumerate(matches[:3], start=1):
        percent = choice.match_percent(answers)
        
        header_text = f"{index}. {choice.name}: {total} points ({percent}% match)"
        
        if index == 1:
            header_text += " — Your top match!"

        match_label = tk.Label(
            window, 
            text=header_text, 
            font=("Arial", 12, "bold" if index == 1 else "normal")
        )
        match_label.pack(anchor="w", padx=20, pady=(10, 2))

        desc_label = tk.Label(
            window, 
            text=choice.description, 
            wraplength=400, 
            justify="left",
            font=("Arial", 10)
        )
        desc_label.pack(anchor="w", padx=35, pady=(0, 8))

    close_button = tk.Button(window, text="Close", command=window.destroy, width=12)
    close_button.pack(pady=20)import tkinter as tk

def show_results(window: tk.Toplevel, assessment, answers: list) -> None:
    for widget in window.winfo_children():
        widget.destroy()

    title_label = tk.Label(window, text="Your Results", font=("Arial", 18, "bold"))
    title_label.pack(pady=(15, 10))

    matches = assessment.top_matches(answers)

    for index, (total, choice) in enumerate(matches[:3], start=1):
        percent = choice.match_percent(answers)
        
        header_text = f"{index}. {choice.name}: {total} points ({percent}% match)"
        
        if index == 1:
            header_text += " — Your top match!"

        match_label = tk.Label(
            window, 
            text=header_text, 
            font=("Arial", 12, "bold" if index == 1 else "normal")
        )
        match_label.pack(anchor="w", padx=20, pady=(10, 2))

        desc_label = tk.Label(
            window, 
            text=choice.description, 
            wraplength=400, 
            justify="left",
            font=("Arial", 10)
        )
        desc_label.pack(anchor="w", padx=35, pady=(0, 8))

    close_button = tk.Button(window, text="Close", command=window.destroy, width=12)
    close_button.pack(pady=20)
