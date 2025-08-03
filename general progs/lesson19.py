import random
options = ("ROCK", "PAPER", "SCISSORS")
player = None
computer = random.choice(options)
running = True

while player not in options:
    player = input("Enter a choice (r, ps, s): ")

print(f"player : {player}")
print(f"computer : {computer}")

if player == computer:
    print("IT'S A TIE !")

elif player == "ROCK" and computer == "SCISSORS":
    print("You Won !!✅")

elif player == "PAPER" and computer == "ROCK":
    print("You Won !!✅")

elif player == "SCISSORS" and computer == "PAPER":
    print("You Won !! ✅")

else:
    print("You Lost ! 😂🤣")
