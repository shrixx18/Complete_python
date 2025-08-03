# quiz game

ques = (("What is the largest country"),
        ("whos the presisdent of russia"),
        ("Where is the highest mountain"),
        ("Who is PM of India"),
        ("What brics"))

options = (("A. China", "B. India", "C. USA", "D. Russia"),
           ("A. Vlodymyr Zelensky", "B. Obama", "C. Putin", "D. Patna"),
           ("A. India", "B. China", "C. Nepal", "D. Bhutan"),
           ("A. Rahul Gandhi", "B. Narendra Modi",
            "C. Aditi Mystry", "D. Sunny Leone"),
           ("A. Mud", "B. Icecream", "C. group of nations", "D. nothing"))

answers = (("D"), ("C"), ("C"), ("B"), ("C"))
guesses = []
score = 0
q_num = 0

for q in ques:
    print("---------------------")
    print(q)
    for o in options[q_num]:
        print(o)
    guess = input("enter (A, B, C ,D): ").upper()
    guesses.append(guess)
    if guess == answers[q_num]:
        score += 1
        print("CORRECT !!")
    else:
        print("INCORRECT !!")
        print(f"{answers[q_num]} is the correct answer")
    q_num += 1

print("---------------------")
print("       RESULTS       ")
print("---------------------")

print("answers : ", end="")
for answer in answers:
    print(answer, end="")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end="")

print()
score = int((score / len(ques)) * 100)
print(f"Your score is {score} %")
