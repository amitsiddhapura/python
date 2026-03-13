import random

# randomint = random.randint(1,100) % 3

# if randomint == 0:
#     computer_choice = "scissors"
# elif randomint == 1:
#     computer_choice = "rock"
# elif randomint == 2:
#     computer_choice = "paper"
# else:
#     computer_choice = "scissors"

computer_choice = random.choice(["rock", "paper", "scissors"])

user_choice = input("Do you want rock, paper, scissors?\n")

if(computer_choice == user_choice):
    print("TIE")
elif user_choice == "rock" and computer_choice == "scissors":
    print("WIN")
elif user_choice == "paper" and computer_choice == "rock":
    print("WIN")
elif user_choice == "scissors" and computer_choice == "paper":
    print("WIN")
else:
    print("You Lose, computer wins")

print("computer choice was:" + computer_choice)