from question import Question
from choice import Choice
from choice_loader import load_choices
from score_loader import load_questions_and_scores


# Return the total from a (total, choice) pair. The sort below uses it.
def get_total(pair: tuple) -> int:
    return pair[0]


class Assessment:
    # Create an assessment. It stores the list of questions and the list of choices.
    def __init__(self, questions: list, choices: list):
        self.questions = questions
        self.choices = choices

    # Return the best matches as (total, choice) pairs, highest total first.
    def top_matches(self, answers: list, count: int = 3) -> list:
        ranked = []
        for choice in self.choices:
            total = choice.score(answers)
            pair = (total, choice)
            ranked.append(pair)

        ranked.sort(key=get_total, reverse=True)

        top = []
        for i in range(count):
            if i < len(ranked):
                top.append(ranked[i])
        return top


# Read both data files and return an Assessment that holds all the questions and choices.
def load_assessment(choices_path: str, questions_path: str) -> Assessment:
    choice_details = load_choices(choices_path)
    question_texts, scores = load_questions_and_scores(questions_path)

    question_list = []
    for text in question_texts:
        question = Question(text)
        question_list.append(question)

    choice_list = []
    for name in choice_details:
        if name not in scores:
            raise ValueError(name + " is in the choices file but has no scores.")
        description = choice_details[name]
        choice = Choice(name, description, scores[name])
        choice_list.append(choice)

    return Assessment(question_list, choice_list)
