# Program 45: Rock Paper Scissors
import random
choices = ["rock", "paper", "scissors"]
player = input("rock, paper or scissors? ").lower()
comp = random.choice(choices)
print("Computer chose:", comp)
if player not in choices:
    print("Invalid choice")
elif player == comp:
    print("Draw!")
elif (player, comp) in [("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")]:
    print("You win!")
else:
    print("You lose!")
