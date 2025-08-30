#TIME MATH CHALLENGER
import random
import time

OPERATORS = ["+","-","*"]
MIN_OPERAND = 2
MAX_OPERAND = 10
TOTAL_PROBLEMS = 12

def generate_problem() :
    left = random.randint(MIN_OPERAND,MAX_OPERAND)
    right = random.randint(MIN_OPERAND,MAX_OPERAND)
    operator = random.choice(OPERATORS)

    expr = str(left) + " " + operator + " " + str(right)
    answer = eval(expr)
    return expr , answer

# expr ,  answer = generate_problem()
# print(expr,answer)

points = 0
wrong = 0  
input("press enter to start! ")
print("--------------------- ")

start_time = time.time()

for i in range(TOTAL_PROBLEMS):
    expr , answer = generate_problem()
    while True:
        guess = input("problem #"+str(i+1)+": " + expr + " = ")
        if guess == str(answer):
            points += 1
            break

end_time = time.time()
total_time = round(end_time - start_time , 2)
print("you solved ",points ," math problems in", total_time ,"seconds , good job !")
print("--------------------- ")
