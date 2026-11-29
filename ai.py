from game import get_score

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

    EMPTY_LOT = 0
    HUMAN_OWNED = 1
    AGENT_OWNED = -1

    number_of_agent_owned_corners = 0
    number_of_human_owned_corners = 0

    current_column_value = 0

    for board_row, board_column in board:
        current_column_value =  get.column data == 1/-1/0
        

    for row, column in corners_coordinates_list:
        for column in row:
            if column == 

e


    # Letar efter tomma rutor.
    for row in board:
        for lot in row:

            if lot in corners_coordinates_list:
                if lot == EMPTY_LOT:
                    return False

            # Om inga tomma rutor finns är spelet slut.
            return True
        # Går igenom varje rad och kolumn.
    for row in board[row]:
        current_row = row 
        for column in board[column]:
            current_column = column
