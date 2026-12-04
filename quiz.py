
def run_quiz(questions):
    print("Rate each statement from 1 to 5: 1 = strongly disagree, 5 = strongly agree\n")
    answers = []
    total = len(questions)

    for index, question in enumerate(questions, start=1):
        while True:
            raw_input = input(f"Question {index} of {total} - {question} (1-5): ").strip()

            # Blank answer -> ask again
            if not raw_input:
              print("Blank answers are not allowed. Please enter a whole number from 1 to 5.")
              continue

            # Check if it's a valid number
            try:
                num_float = float(raw_input)
            except ValueError:
                print("Invalid input: It must be a number. Try again.")
                continue

            # Check if it's a whole number (rejects 3.5)
            if not num_float.is_integer():
                print("Invalid input: It must be a whole number. Try again.")
                continue

            # Check if it's between 1 and 5 (rejects 7 or 0)
            num_int = int(num_float)
            if num_int < 1 or num_int > 5:
                print("Invalid input: It must be from 1 to 5. Try again.")
                continue

             # Save valid answer and move to the next question
            answers.append(num_int)
            break
    return answers

if __name__ == "__main__":
    test_questions = [
        "I like pizza.",
        "I'd rather read than watch TV.",
        "Mornings are my best time."
    ]
    results = run_quiz(test_questions)
    print("\nRecorded answers are:", results)
