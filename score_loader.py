# STAND IN for a teammate's Role 2 file. Replace it with the real score_loader.py when it is ready.
import sys


# Read questions.txt and return a list of questions and a dictionary of scores for each choice.
def load_questions_and_scores(file_path):
    questions = []
    scores = {}

    try:
        questions_file = open(file_path, "r")
    except FileNotFoundError:
        print("Could not find the file " + file_path + ". Check the name and the folder.")
        sys.exit()

    line_number = 0
    for line in questions_file:
        line_number = line_number + 1
        line = line.strip()

        # Skip blank lines.
        if line == "" or ":" not in line:
            continue

        parts = line.split(":", 1)
        left_side = parts[0].strip()
        right_side = parts[1].strip()

        # A line like "Q1: some statement" is a question.
        if left_side.startswith("Q") and left_side[1:].isdigit():
            questions.append(right_side)
            continue

        # Any other line like "Nursing: 5" is a score for the last question.
        if not right_side.isdigit():
            print("Warning: line " + str(line_number) + " has a score that is not a number, so it was skipped.")
            continue

        score = int(right_side)
        if score < 1 or score > 5:
            print("Warning: line " + str(line_number) + " has a score outside 1 to 5, so it was skipped.")
            continue

        if left_side not in scores:
            scores[left_side] = []
        scores[left_side].append(score)

    questions_file.close()

    # Check that every choice has exactly one score for every question.
    for choice_name in scores:
        if len(scores[choice_name]) != len(questions):
            print("Problem: " + choice_name + " has " + str(len(scores[choice_name]))
                  + " scores but there are " + str(len(questions)) + " questions.")

    return questions, scores
