# RPS Extended CLI

A modular Python command-line game that expands classic Rock, Paper, Scissors to 5 choices (**Rock, Paper, Scissors, Lizard, Spock**) using dictionary-based win rules and `random.choice()`.

## Planned Features

- **5-Choice Game Rules:** Full support for Rock, Paper, Scissors, Lizard, and Spock with clear outcome explanations.
- **Dictionary-Driven Logic:** Clean O(1) win/loss lookup using a Python dictionary instead of deeply nested `if/elif` chains.
- **Computer Opponent:** Randomized move selection powered by Python's built-in `random.choice()`.
- **Input Validation:** Handles case-insensitive input, invalid choices, and quit commands gracefully.
- **Score Tracking:** Tracks player wins, computer wins, and ties across rounds.

## Win Rules Overview

- **Scissors** cuts **Paper** & decapitates **Lizard**
- **Paper** covers **Rock** & disproves **Spock**
- **Rock** crushes **Lizard** & crushes **Scissors**
- **Lizard** poisons **Spock** & eats **Paper**
- **Spock** smashes **Scissors** & vaporizes **Rock**

## Project Structure
rps-extended-cli/
├── main.py
├── .gitignore
└── README.md
## How to Run

```bash
python main.py