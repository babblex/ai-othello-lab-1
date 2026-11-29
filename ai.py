from game import HUMAN_MOVE, AGENT_MOVE
from game import check_current_board_status

# Points for each square on the board.
# Corners (5 points) can never be flipped, edges (2 points) only along the edge,
# the centre (1 point) can be flipped from every direction.
POSITION_POINTS = [
    [5, 2, 2, 5],
    [2, 1, 1, 2],
    [2, 1, 1, 2],
    [5, 2, 2, 5]
]


def positionbased_heuristic(board):
    """Estimate how good the board is for the agent, based on where the discs are placed. 
    Corners are worth the most.

    Args:
        board: The current game board.

    Returns:
        int: A positive value is good for the agent, a negative value is good for the human.
    """
    score = 0

    # Go through every square and add or subtract its points.
   
    # Go through the rows 0-3.
    for row in range(4):
        # Go through the columns 0-3 in the current row.
        for column in range(4):

            # If the agent owns the square
            if board[row][column] == AGENT_MOVE:
                # then add the square's points to the score.
                score += POSITION_POINTS[row][column]

            # If the human owns the square
            elif board[row][column] == HUMAN_MOVE:
                # then subtract the square's points from the score.
                score -= POSITION_POINTS[row][column]

    return score
