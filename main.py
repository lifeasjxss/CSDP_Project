import choice_loader
import score_loader
import quiz
import scoring_final

choices_details = choice_loader.load_choices("data/choices.txt")
questions, scores = score_loader.load_questions_and_scores("data/questions.txt")
answers = quiz.ask_all_questions(questions)
scoring_final.show_results(answers, scores, choices_details)

