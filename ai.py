from game import get_score, get_winner, HUMAN_MOVE, AGENT_MOVE, get_valid_moves, update_board, check_current_board_status
import time

# Points for each square on the board.
# Corners (5 points) can never be flipped, edges (2 points) only along the edge,
# the centre (1 point) can be flipped from every direction.
POSITION_POINTS = [
    [5, 2, 2, 5],
    [2, 1, 1, 2],
    [2, 1, 1, 2],
    [5, 2, 2, 5]
]

# global variable
examined_nodes = 0

# Start time of the current search.
start_time = None

POSITION_WEIGHT = 1
DISCS_WEIGHT = 1
CORNER_WEIGHT = 1
VULNERABILITY_WEIGHT = 1
# Value for a finished game. Must be larger than any heuristic score.
WIN_SCORE = 1000

# Maximum allowed search time in seconds. Lower than five for safety margin
MAX_SEARCH_TIME = 4.5

class SearchTimeout(Exception):
    """Raised when the search time limit is reached. This gives us a "home made" exception to use."""
    pass

def position_based_heuristic(board):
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


def heuristic_evaluation_function(board):
    """Combine all heuristics into one value for the board.
        At the moment, all heuristics have the same weight.
    
    Args:
        board: The current game board.
        
    Returns:
        int: A positive value is good for the agent, a negative value is good for the human.
    """

    # Call each heuristic with the same board.
    position_score = position_based_heuristic(board)
    discs_score = number_of_discs_heuristic(board)
    corner_score = corner_based_heuristic(board)
    vulnerability_score = check_vulnerable_discs_heuristic(board)

    # Multiply each result with its weight and add them together.
    total_score = (
        position_score * POSITION_WEIGHT
        + discs_score * DISCS_WEIGHT
        + corner_score * CORNER_WEIGHT
        + vulnerability_score * VULNERABILITY_WEIGHT
    )

    return total_score

def terminal_evaluation_function(board):
    """Give the final value of a board where the game is over.
        Function is called when the game is over (we decide when).

    Args:
        board: A finished game board.

    Returns:
        int: WIN_SCORE if the agent won, -WIN_SCORE if the human won, 0 for a draw.
    """

    # Use the game's own win condition.
    winner = get_winner(board)

    # The agent won.
    if winner == AGENT_MOVE:
        return WIN_SCORE
    # The human won.
    elif winner == HUMAN_MOVE:
        return -WIN_SCORE
    # Draw
    else:
        return 0


def check_vulnerable_discs_heuristic(board):
    """Evaluate the board based on the vulnerability of each player's discs."""

    #get list with all valid moves
    all_valid_moves = get_valid_moves(board)

    #lists to keep track of vulnerable discs
    vulnerable_human_discs = []
    vulnerable_agent_discs = []

    #simulate each players moves and check if good.
    for row, column in all_valid_moves:
        #Here we get a new board with the flipped discs
        new_agent_board = update_board(board, row, column, AGENT_MOVE)
        new_human_board = update_board(board, row, column, HUMAN_MOVE)

        #Go through all coordinates on the game board                        
        for check_row in range(4):
            for check_column in range(4):

                #Check if the new agent board has better disc score than old.
                #(Check if a human disc has been flipped by the agent.)
                if new_agent_board[check_row][check_column] == AGENT_MOVE and board[check_row][check_column] == HUMAN_MOVE:
                    #Double check the coordinate not already in list.
                    if (check_row,check_column) not in vulnerable_human_discs:
                        vulnerable_human_discs.append((check_row,check_column))

                #Check if an agent disc has been flipped by the human.
                if new_human_board[check_row][check_column] == HUMAN_MOVE and board[check_row][check_column] == AGENT_MOVE:
                    if (check_row,check_column) not in vulnerable_agent_discs:
                        vulnerable_agent_discs.append((check_row,check_column))
    
    # Calculate the difference in vulnerable discs between the players.
    score = len(vulnerable_human_discs) - len(vulnerable_agent_discs)
    return score


def cut_off_test(board, depth, max_depth):
    """Determine wheter the search should stop at the current node."""

    # Check if the search time limit has been reached.
    if start_time is not None:
        elapsed_time = time.perf_counter() - start_time

        if elapsed_time >= MAX_SEARCH_TIME:
            raise SearchTimeout()

    #Check if the board is full or the maximum search depth is reached.
    if check_current_board_status(board) == True or depth >= max_depth:
        return True
    else:
        return False


def find_max_value(board, alpha, beta, depth, max_depth):
    """Find the maximum evaluation value for the agent."""

    global examined_nodes
    examined_nodes +=1

    #Check if we need to keep searching
    if cut_off_test(board, depth, max_depth) == False:

        #the highest value to be found in the current max-node, start with the smallest possible
        highest_value = float("-inf")

        #get list with all valid moves
        all_valid_moves = get_valid_moves(board)

        #go through valid moves
        for row, column in all_valid_moves:

            #simulate a possible move for the agent
            new_agent_board = update_board(board, row, column, AGENT_MOVE)

            #simulate humans next move
            human_simulated_min_value = find_min_value(new_agent_board, alpha, beta, depth + 1, max_depth)

            #Check if highest value should update to bigger number
            if human_simulated_min_value > highest_value:
                highest_value = human_simulated_min_value

            #finally alpha beta pruning
            if highest_value >= beta:
                return highest_value

            #update alpha
            if highest_value >= alpha:
                alpha = highest_value
            
        #normal Mini-Max no pruning done
        return highest_value
            
    else:
        if check_current_board_status(board) == True:
            result = terminal_evaluation_function(board)
            return result
        else:
            return heuristic_evaluation_function(board)


def find_min_value(board, alpha, beta, depth, max_depth):
    """Find the minimum evaluation value for the human."""

    global examined_nodes
    examined_nodes += 1


    #Check if we need to keep searching
    if cut_off_test(board, depth, max_depth) == False:

        #the lowest value to be found in the current min-node, start with the highest possible
        lowest_value = float("+inf")

        #get list with all valid moves
        all_valid_moves = get_valid_moves(board)

        #go through valid moves
        for row, column in all_valid_moves:

            #simulate a possible move for the human
            new_human_board = update_board(board, row, column, HUMAN_MOVE)

            #simulate agents next move
            agent_simulated_max_value = find_max_value(new_human_board, alpha, beta, depth + 1, max_depth)

            #Check if lowest value should update to smaller number
            if agent_simulated_max_value < lowest_value:
                lowest_value = agent_simulated_max_value

            #finally alpha beta pruning
            if lowest_value <= alpha:
                return lowest_value

            #update beta
            if lowest_value <= beta:
                beta = lowest_value
            
        #normal Mini-Max no pruning done
        return lowest_value
            
    else:
        if check_current_board_status(board) == True:
            result = terminal_evaluation_function(board)
            return result
        else:
            return heuristic_evaluation_function(board)


def alpha_beta_search(board, max_depth):
    """Find the best move for the agent with alpha-beta pruning.

    Args:
        board: The current game board.
        max_depth: How many moves ahead the search may look.

    Returns:
        tuple: The (row, column) of the best move, or None if there is no valid move.
    """

    global examined_nodes

    # Count from the root node.
    examined_nodes += 1

    # Best value the agent is sure to achieve so far.
    alpha = float("-inf")
    # Best value the human is sure to achieve so far.
    beta = float("inf")

    # To keep track of the best value found so far, start with the smallest possible.
    best_value = float("-inf")
    # To keep track of the move that gave the best value.
    best_move = None

    # Get all valid moves for the agent.
    all_valid_moves = get_valid_moves(board)
    # Then go through every valid move.
    for row, column in all_valid_moves:

        # Simulate the agent's move on a copy of the board.
        new_agent_board = update_board(board, row, column, AGENT_MOVE)

        # Then let the human answer. One move has been made - so depth is 1.
        value = find_min_value(new_agent_board, alpha, beta, 1, max_depth)

        # Save the move if it's better than the best so far.
        if value > best_value:
            best_value = value
            best_move = (row, column)

        # Update alpha with the best value so far.
        if best_value > alpha:
            alpha = best_value
    # Return the coordinates of the best move.
    return best_move


def find_best_move(board):
    """Find the agent's move with iterative deepening and a time limit.
    The search is done by alpha_beta_search.

    Args:
        board: The current game board.

    Returns:
        tuple: The best move (row, column), the deepest completed search depth
            and the number of examined nodes.
    """

    global examined_nodes
    global start_time

    # Count the nodes from zero for this move.
    examined_nodes = 0

    # Start the timer.
    start_time = time.perf_counter()

    # Get all valid moves for the agent.
    all_valid_moves = get_valid_moves(board)

    # No valid moves means there is nothing to search.
    if len(all_valid_moves) == 0:
        start_time = None
        return None, 0, 0

    # Fallback move, used if not even depth 1 is completed in time.
    best_move = all_valid_moves[0]

    # The depth of the next search.
    max_depth = 1
    # The deepest search that was completed.
    completed_depth = 0

    try:
        # Search one depth deeper each time, until the board is full or the time is up.
        while max_depth <= len(all_valid_moves) and time.perf_counter() - start_time < MAX_SEARCH_TIME:

            try:
                # Search the whole tree down to max_depth.
                move = alpha_beta_search(board, max_depth)

            except SearchTimeout:
                # The time ran out in the middle of this depth.
                # Keep the move from the last completed depth.
                break

            # The search at this depth was completed, so save its result.
            best_move = move
            completed_depth = max_depth
            max_depth += 1

    finally:
        # The search is over, so stop the timer.
        start_time = None
    
    return best_move, completed_depth, examined_nodes

