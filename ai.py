from game import HUMAN_MOVE, AGENT_MOVE
from game import get_score, check_current_board_status

# Points for each square on the board.
# Corners (5 points) can never be flipped, edges (2 points) only along the edge,
# the centre (1 point) can be flipped from every direction.
POSITION_POINTS = [
    [5, 2, 2, 5],
    [2, 1, 1, 2],
    [2, 1, 1, 2],
    [5, 2, 2, 5]
]


def evaluate(board):
    """Estimate how good the board is for the agent.

    Args:
        board: The current game board.

    Returns:
        int: A positive value is good for the agent, a negative value is good for the human.
    """

    # If the board is full, the number of discs decides the winner.
    # Multiply by 100 so that a real win always counts the most and agent will not
    # get distracted with "a better"-move that is actually worth less points in reality.
    if check_current_board_status(board):
        human_score, agent_score = get_score(board)
        return (agent_score - human_score) * 100

    score = 0

    # Go through every square and add or subtract its weight.
    for row in range(4):
        for column in range(4):

            if board[row][column] == AGENT_MOVE:
                score += POSITION_POINTS[row][column]

            elif board[row][column] == HUMAN_MOVE:
                score -= POSITION_POINTS[row][column]

    return score
