class Choice:
    # Create a choice. It stores a name, a description and a list of scores.
    def __init__(self, name: str, description: str, scores: list):
        self.name = name
        self.description = description
        self.scores = scores

    # Return this choice's total. Multiply each answer by the score for the same question, then add.
    def score(self, answers: list) -> int:
        total = 0
        for i in range(len(answers)):
            answer = answers[i]
            choice_score = self.scores[i]
            total = total + answer * choice_score
        return total

    # Return the match percentage. It is the total divided by the highest possible total.
    def match_percent(self, answers: list) -> int:
        total = self.score(answers)
        highest_possible = 25 * len(answers)
        percent = round(total / highest_possible * 100)
        return percent
