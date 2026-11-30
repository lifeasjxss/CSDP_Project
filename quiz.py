# STAND IN for a teammate's Role 3 file. Replace it with the real quiz.py when it is ready.


# Ask one question until the user gives a whole number from 1 to 5.
def ask_one_question(question_text, question_number, total_questions):
    print("")
    print("Question " + str(question_number) + " of " + str(total_questions))
    print(question_text)

    while True:
        answer_text = input("Your answer (1 to 5): ").strip()

        if answer_text == "":
            print("Please type an answer.")
            continue

        try:
            answer = int(answer_text)
        except ValueError:
            # The text is not a whole number. Check if it is a decimal number.
            try:
                float(answer_text)
                print("The answer must be a whole number.")
            except ValueError:
                print("The answer must be a number.")
            continue

        if answer < 1 or answer > 5:
            print("The answer must be from 1 to 5.")
            continue

        return answer


# Show the scale, ask every question and return the answers in question order.
def ask_all_questions(questions):
    print("Rate each statement from 1 to 5.")
    print("1 = strongly disagree, 5 = strongly agree")

    answers = []
    for index in range(len(questions)):
        answers.append(ask_one_question(questions[index], index + 1, len(questions)))
    return answers
