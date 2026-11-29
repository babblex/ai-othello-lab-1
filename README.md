# Othello – Lab 1 (DA272E)

A simplified 4×4 Othello game developed using Python, Flask, HTML, CSS and JavaScript.

The human player plays against an AI agent that uses Minimax with alpha-beta pruning, heuristic evaluation and iterative deepening.

## Provided framework

The provided Othello-FX framework was reviewed as a
reference but was not used or modified. Instead, we
developed our own implementation using Python, Flask,
HTML, CSS and JavaScript.

## Requirements

- Python 3
- Flask
- A web browser

## Installation

Open a terminal in the project directory and install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the application

Start the Flask server:

```bash
python app.py
```

Open the following address in your web browser:

http://localhost:8082

## How to play

- The human player uses black discs and always starts.
- The AI agent uses white discs.
- Both players can place a disc on any empty square.
- Opponent discs are flipped when enclosed between two discs belonging to the same player.
- The game ends when the board is full.
- The player with the most discs wins.

## AI implementation

The AI uses alpha-beta pruning with four heuristics:

- Position-based evaluation
- Number of discs
- Corner ownership
- Disc vulnerability

Iterative deepening allows the agent to search progressively deeper within a search time limit of 4.5 seconds.

## Project structure

| File | Description |
|---|---|
| app.py | Flask server and game management |
| game.py | Game rules and board operations |
| ai.py | Search algorithm and evaluation functions |
| templates/index.html | User interface |
| static/css/style.css | Styling and layout |
| static/js/script.js | Frontend logic and server communication |
| requirements.txt | Python dependencies |