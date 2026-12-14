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