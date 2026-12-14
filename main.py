import random
choices = ("rock","paper","scissors","lizard","spock")
WIN_RULES = {
    "rock" : ("scissors","lizard"),
    "paper" : ("rock","spock"),
    "scissors" : ("paper","lizard"),
    "lizard" : ("paper","spock"),
    "spock" : ("scissors","rock")
}