from question import Question 
from choice import Choice 
from assessment import Assessment, load_assessment 
 
questions = [Question("Q1"), Question("Q2"), Question("Q3")] 
choices = [ 
    Choice("Nursing", "Nurses care for patients.", [5, 2, 4]), 
    Choice("Computer Science", "Computer scientists build software.", [2, 1, 5]), 
    Choice("Environmental Science", "Environmental scientists study nature.", [3, 5, 3])
] 
test = Assessment(questions, choices) 
answers = [5, 1, 4] 
 
for total, choice in test.top_matches(answers): 
    print(choice.name, total, str(choice.match_percent(answers)) + "%") 
 
real = load_assessment("data/choices.txt", "data/questions.txt") 
print(len(real.questions), "questions,", len(real.choices), "choices")