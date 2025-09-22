import random

print("----- ROCK PAPER SCISSORS -----")

while True:
    # Player choice
    user = input("Enter Rock, Paper, or Scissors (or 'q' to quit): ").lower()
    
    if user == "q":
        print("Thanks for playing! Goodbye 👋")
        break

    if user not in ["rock", "paper", "scissors"]:
        print("Invalid choice, try again!")
        continue

    # Computer choice
    computer = random.choice(["rock", "paper", "scissors"])
    print(f"Computer chose: {computer}")

    # Decide winner
    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win! 🎉")
    else:
        print("You lose! 😢")
