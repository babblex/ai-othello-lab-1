# Global variables
EMPTY_LOT = 0
HUMAN_MOVE = 1
AGENT_MOVE = -1


def main_game():
    board = create_board()

    board = update_board(board, 0, 0, HUMAN_MOVE)
    board = update_board(board, 0, 1, AGENT_MOVE)
    board = update_board(board, 0, 2, HUMAN_MOVE)

    for row in board:
        print(row)

    print("Score:", get_score(board))
    print("Game over:", check_current_board_status(board))
    print("Valid moves:", get_valid_moves(board))


def create_board():
    board = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]

    return board


def is_move_valid(board, row, column):
    """Check whether a move is valid.

    Args:
        board: The current game board.
        row: The selected row.
        column: The selected column.

    Returns:
        bool: True if the move is valid, otherwise False.
    """

    # Kontrollerar att spelaren inte försöker placera en bricka utanför brädet.
    if row < 0 or row > 3 or column < 0 or column > 3:
        return False

    #Kontrollerar om den valda rutan är tom.
    if board[row][column] == EMPTY_LOT:
        return True

    #Om rutan inte är tom är draget ogiltigt.
    return False


def get_valid_moves(board):
    """Find all valid moves on the game board.

    Args:
        board: The current game board.

    Returns:
        list: A list of valid move coordinates.
    """
    valid_moves = []

    # Går igenom varje rad och kolumn.
    for row in range(4):
        for column in range(4):

            # Sparar koordinaterna om draget är giltigt. alltså = True
            if is_move_valid(board, row, column):
                # lägg koordinaten i listan 
                valid_moves.append((row, column))

    return valid_moves


def copy_board(board):
    """Create an independent copy of the game board for the agent to test moves on.

    Args:
        board: The current game board.

    Returns:
        list: A copy of the game board.
    """
    new_board = []

    for row in board:
        new_row = row.copy()
        new_board.append(new_row)

    return new_board


def update_board(board, row, column, player):
    """Update the board by placing a player's disc.

    Args:
        board: The current game board.
        row: The selected row.
        column: The selected column.
        player: The player making the move.

    Returns:
        list: The updated game board.
    """

    # Kontrollerar om draget är giltigt.
    if is_move_valid(board, row, column) == False:
        raise ValueError("Invalid move")

    # Skapar en kopia för att inte ändra originalbrädet.
    new_board = copy_board(board)

    # Placerar spelarens bricka.
    new_board[row][column] = player

    # Vänder motståndarens inneslutna brickor.
    new_board = flip_discs(new_board, row, column, player)

    return new_board


def flip_discs(board, row, column, player):
    """Flip captured opponent discs.

    Args:
        board: The current game board.
        row: The row of the placed disc.
        column: The column of the placed disc.
        player: The player making the move.

    Returns:
        list: The updated game board.
    """

    # Bestämmer vem motståndaren är.
    if player == HUMAN_MOVE:
        opponent = AGENT_MOVE
    else:
        opponent = HUMAN_MOVE

    # Alla åtta riktningar som kan undersökas.
    directions = [
        (-1, 0),   # Upp
        (1, 0),    # Ner
        (0, -1),   # Vänster
        (0, 1),    # Höger
        (-1, -1),  # Upp vänster
        (-1, 1),   # Upp höger
        (1, -1),   # Ner vänster
        (1, 1)     # Ner höger
    ]

    # Undersöker en riktning i taget.
    for row_direction, column_direction in directions:

        current_row = row + row_direction
        current_column = column + column_direction

        captured_discs = []

        # Fortsätter så länge koordinaterna är inom brädet.
        while (
            0 <= current_row <= 3
            and 0 <= current_column <= 3
        ):

            # Sparar motståndarens brickor.
            if board[current_row][current_column] == opponent:
                captured_discs.append(
                    (current_row, current_column)
                )

            # Om vi hittar spelarens egen bricka
            # är motståndarens brickor inneslutna.
            elif board[current_row][current_column] == player:

                for captured_row, captured_column in captured_discs:
                    board[captured_row][captured_column] = player

                break

            # Om vi hittar en tom ruta avbryts sökningen.
            else:
                break

            # Fortsätter till nästa ruta i samma riktning.
            current_row += row_direction
            current_column += column_direction

    return board


def check_current_board_status(board):
    """Check whether the game is over.

    Args:
        board: The current game board.

    Returns:
        bool: True if the board is full, otherwise False.
    """

    # Letar efter tomma rutor.
    for row in board:
        for lot in row:

            if lot == EMPTY_LOT:
                return False

    # Om inga tomma rutor finns är spelet slut.
    return True


def get_score(board):
    """Calculate the human and agent scores.

    Args:
        board: The current game board.

    Returns:
        tuple: The human score and agent score.
    """
    human_score = 0
    agent_score = 0

    # Går igenom alla rutor på spelbrädet.
    for row in board:
        for lot in row:

            if lot == HUMAN_MOVE:
                human_score += 1

            elif lot == AGENT_MOVE:
                agent_score += 1

    return human_score, agent_score


def get_winner(board):
    """Determine the winner of the game.

    Args:
        board: The current game board.

    Returns:
        int: Human, agent or 0 for a draw.
    """
    human_score, agent_score = get_score(board)

    if human_score > agent_score:
        return HUMAN_MOVE

    elif agent_score > human_score:
        return AGENT_MOVE

    else:
        return 0


if __name__ == "__main__":
    main_game()