import sys
import random

print("")
plChoice = input(
    "Enter...\n1 for Rock, \n2 for Paper, or \n3 for Scissors: \n\n")

player = int(plChoice)

if player < 1 | player > 3:
    sys.exit("You must enter 1,2 or 3")

compChoice = random.choice("123")

comp = int(compChoice)

print("")
print("You chose " + plChoice + ".")
print("Pyhton chose " + compChoice + ".")
print("")

if player == 1 and comp == 3:
    print("🍾You Won !")
elif player == 2 and comp == 1:
    print("🍾You Won !")
elif player == 3 and comp == 2:
    print("🍾You Won !")
elif player == comp:
    print("😒Tie game !")
else:
    print("🐍Python Won !")
