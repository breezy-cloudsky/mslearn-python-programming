import random

# Display the game title
print("Rock, Paper, Scissors!")
print("-" * 23)
wins = 0
losses = 0
ties = 0
valid_choices = ["rock", "paper", "scissors"]

while True:
    # Get and display the player's choice
    player = input("Enter your choice (rock, paper, scissors): ").lower()
    print(f"You chose: {player}")
    # Check if the player's choice is invalid
    if player not in valid_choices:
        # Display an invalid input message
        print("Invalid choice. Please enter rock, paper, or scissors.")
        continue

    # Generate the computer's choice
    computer = random.choice(valid_choices)
    print(f"Computer chose: {computer}")
    # Determine the winner
    if player == computer:
        print("It's a tie!")
        ties += 1
    elif player == "rock" and computer == "scissors":
        print("You win! Rock crushes scissors.")
        wins += 1
    elif player == "paper" and computer == "rock":
        print("You win! Paper covers rock.")
        wins += 1
    elif player == "scissors" and computer == "paper":
        print("You win! Scissors cuts paper.")
        wins += 1
    else:
        print(f"Computer wins! {computer.capitalize()} beats {player}.")
        losses += 1

    print(f"Score: {wins} wins, {losses} losses, {ties} ties")
    if input("Play again? (y/n): ").lower() != "y":
        break

print(f"Final score: {wins} wins, {losses} losses, {ties} ties")