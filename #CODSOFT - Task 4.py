#CODSOFT - Task 4
#CODSOFT - Task 4: Rock-Paper-Scissors
#Created by Sanjana

import random

print("--- ROCK PAPER SCISSORS GAME ---")
print("Rules: Rock beats Scissors, Scissors beats Paper, Paper beats Rock")

user_score = 0
computer_score = 0

while True:
    print("\nChoose: rock / paper / scissors")
    user = input("Your choice: ").strip().lower()
    
    if user not in ["rock", "paper", "scissors"]:
        print("Please type rock, paper or scissors only!")
        continue
    computer = random.choice(["rock", "paper", "scissors"])
    print(f"You chose: {user}")
    print(f"Computer chose: {computer}")
    
    if user == computer:
        print("It's a Tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        print("You Win this round!")
        user_score += 1 
    else:
        print("Computer Wins this round!")
        computer_score += 1
        
    print(f"Computer - You: {user_score} | Computer: {computer_score}")
    
    again = input("Play again? (yes/no): ").strip().lower()
    if again == "yes" or again == "y":
        continue
    else:
        print(f"\nFinal Score - You: {user_score} | Computer: {computer_score}")
        print("Thanks for playing!")
        break        