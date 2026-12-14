import random
choices = ("rock","paper","scissors","lizard","spock")
WIN_RULES = {
    "rock" : ("scissors","lizard"),
    "paper" : ("rock","spock"),
    "scissors" : ("paper","lizard"),
    "lizard" : ("paper","spock"),
    "spock" : ("scissors","rock")
}

def get_computer_choice(choices):
    return random.choice(choices)

def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return "It's a tie!"
    elif computer_choice in WIN_RULES[player_choice]:
        return "You win!"
    else:
        return "Computer wins!"

def get_player_choice(choices):
    while True:
        player_choice = input("Enter your choices:").strip().lower()
        if player_choice == "q" or player_choice == "quit":
            return None
        if player_choice in choices:
            return player_choice
        print("Invalid choice. Please try again.")


def main():
    wins = 0
    losses = 0
    ties = 0
    print("Welcome to Rock, Paper, Scissors, Lizard, Spock!")
    print("Enter 'q' or 'quit' to exit the game.")

    while True:
        player_choice = get_player_choice(choices)
        if player_choice is None:
            break

        computer_choice = get_computer_choice(choices)

        print(f"You chose: {player_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(player_choice, computer_choice)
        print(result)
        if result == "You win!":
            wins += 1
        elif result == "Computer wins!":
            losses += 1
        else:
            ties += 1

    print("Thanks for playing!")
    print(f"Wins: {wins}, Losses: {losses}, Ties: {ties}")
    print()

if __name__ == "__main__":
    main()