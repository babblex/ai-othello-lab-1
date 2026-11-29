
















































from game import get_score, AGENT_MOVE, HUMAN_MOVE

def number_of_discs_heuristic(board):
    """heuristic that evaluates the board based on the difference in disc counts."""

    #check how much better the agents current score is. 
    human_score, agent_score = get_score(board)

    current_disc_score = agent_score - human_score
    return current_disc_score


def corner_based_heuristic(board):
    """Evaluate the board based on corner ownership."""

    corners_coordinates_list = [
        #top left
        (0, 0),
        #top right
        (0, 3),
        #bottom left
        (3, 0),
        #bottom right
        (3, 3)
    ]

    #create counters
    number_of_agent_owned_corners = 0
    number_of_human_owned_corners = 0

    #loop through corners list and check with the corresponding coordinates in board
    for row, column in corners_coordinates_list:

        #check which coordinate is owned by each player and add to counter
        if board[row][column] == AGENT_MOVE:
            number_of_agent_owned_corners += 1
        elif board[row][column] == HUMAN_MOVE:
            number_of_human_owned_corners += 1


    difference_in_owned_corners = number_of_agent_owned_corners - number_of_human_owned_corners
    return difference_in_owned_corners