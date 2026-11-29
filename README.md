# ai-othello-lab-1

Förstå vad filerna ska göra
Fil                    	Ansvar
app.py	                Flask-server som kopplar webbsidan till Python
game.py	                4×4-bräde, spelregler och drag
ai.py	                Minimax, Alpha-Beta och heuristik
index.html          	Webbsidans innehåll och spelbräde
style.css	            Färger, layout och utseende
script.js	            Hantera klick och kommunikation med Flask

## Pseudocode for alpha-beta pruning (adapted to our code)

Uses the functions and constants from `game.py`.
The agent (`AGENT_MOVE`) is MAX and the human (`HUMAN_MOVE`) is MIN.

```
# Global counter for how many nodes are examined in one search
examined_nodes = 0


def evaluate(board):
    # EVAL(state): heuristic, higher = better for the agent
    human_score, agent_score = get_score(board)
    return agent_score - human_score


def cutoff_test(board, depth, max_depth):
    # CUTOFF_TEST(state, depth): stop at a leaf (board full) or at the depth limit
    return check_current_board_status(board) or depth >= max_depth


def alpha_beta_search(board, max_depth):
    # ALPHA_BETA_SEARCH(state): the agent picks the best move at the root
    examined_nodes = examined_nodes + 1     # the root counts as a node
    v = -infinity
    best_move = None
    alpha = -infinity
    beta = infinity

    for (row, column) in get_valid_moves(board):                    # ACTIONS(state)
        new_board = update_board(board, row, column, AGENT_MOVE)    # RESULT(state, a)
        value = min_value(new_board, alpha, beta, 1, max_depth)
        if value > v:
            v = value
            best_move = (row, column)
        alpha = max(alpha, v)

    return best_move


def max_value(board, alpha, beta, depth, max_depth):
    # Agent's turn
    examined_nodes = examined_nodes + 1
    if cutoff_test(board, depth, max_depth):
        return evaluate(board)

    v = -infinity
    for (row, column) in get_valid_moves(board):
        new_board = update_board(board, row, column, AGENT_MOVE)
        v = max(v, min_value(new_board, alpha, beta, depth + 1, max_depth))
        if v >= beta:
            return v                        # Beta pruning
        alpha = max(alpha, v)
    return v


def min_value(board, alpha, beta, depth, max_depth):
    # Human's turn
    examined_nodes = examined_nodes + 1
    if cutoff_test(board, depth, max_depth):
        return evaluate(board)

    v = infinity
    for (row, column) in get_valid_moves(board):
        new_board = update_board(board, row, column, HUMAN_MOVE)
        v = min(v, max_value(new_board, alpha, beta, depth + 1, max_depth))
        if v <= alpha:
            return v                        # Alpha pruning
        beta = min(beta, v)
    return v
```

### Keeping a computer move under 5 seconds (iterative deepening)

```
def find_best_move(board):
    # Called from app.py after the human has moved
    examined_nodes = 0
    start_time = now()
    best_move = None
    max_depth = 0

    while time since start_time < 4.5 seconds and max_depth < number of empty squares:
        max_depth = max_depth + 1
        best_move = alpha_beta_search(board, max_depth)

    return best_move, max_depth, examined_nodes
```

To stop a single deep search from running past the limit, `cutoff_test`
can also return true when the time is up. The result of that unfinished
depth is then thrown away and the previous depth's move is used.

### In app.py (the TODO in `/make-move`)

```
if not check_current_board_status(board):
    best_move, search_depth, examined_nodes = find_best_move(board)
    board = update_board(board, best_move[0], best_move[1], AGENT_MOVE)
    print the board, search_depth and examined_nodes
```
