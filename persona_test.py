from scoring_final import score_all_choices, show_results

questions = "data/questions.txt"


# Read the scores from questions.txt. Returns a dictionary like {"Nursing": [5, 2, 4]}.
def read_scores(path):
    scores = {}
    file = open(path)
    for line in file:
        line = line.strip()
        parts = line.split(": ")
        if len(parts) == 2 and parts[1].isdigit():
            name = parts[0]
            score = int(parts[1])
            if name not in scores:
                scores[name] = []
            scores[name].append(score)
    file.close()
    return scores


# Answer like a student of this major: 5 for a score of 4 or 5, 1 for a score of 1 or 2, 3 for a 3.
def make_persona_answers(major_scores):
    answers = []
    for score in major_scores:
        if score >= 4:
            answers.append(5)
        elif score <= 2:
            answers.append(1)
        else:
            answers.append(3)
    return answers


scores = read_scores(questions)
descriptions = {}
for name in scores:
    descriptions[name] = ""

print("PERSONA TEST")
for major in ["Chemistry", "Computer Science", "Music"]:
    print("")
    print("Answering like a " + major + " student:")
    answers = make_persona_answers(scores[major])
    show_results(answers, scores, descriptions)

print("")
print("EDIT TEST")
nursing_answers = make_persona_answers(scores["Nursing"])
before = score_all_choices(nursing_answers, scores)["Nursing"]

# Question 18 is at position 17 because counting starts at 0. Change it from 5 to 1.
scores["Nursing"][17] = 1
after = score_all_choices(nursing_answers, scores)["Nursing"]

print("Nursing total before the edit: " + str(before))
print("Nursing total after the edit: " + str(after))
