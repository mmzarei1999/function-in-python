# calculate average score in class :
def calculate_average_score(score_1, score_2, score_3):
    average = (score1 + score2 + score3) / 3
    return average
score1 = float(input("enter first score number : "))
score2 = float(input("enter 2nd score number : "))
score3 = float(input("enter 3rd score number : "))

average = calculate_average_score(score1, score2, score3)
print("average score is : ", average)
if average >= 10 :
    print("well done you are passed ")
else :
    print("sooooo sorry you are failed ")
