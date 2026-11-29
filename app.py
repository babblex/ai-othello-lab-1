from flask import Flask, render_template, jsonify, request
from game import create_board, update_board, is_move_valid
from game import get_score, check_current_board_status
from game import HUMAN_MOVE, AGENT_MOVE
from ai import find_best_move
import time

app = Flask(__name__)

# Global variables
board = create_board()

#börja alltid med human som first player. 
current_player = HUMAN_MOVE
search_depth = 0
examined_nodes = 0


@app.route("/")
def index():
    """ This function handles the index rendering."""
    return render_template('index.html')


@app.route("/game")
def game():
    """Return the current game state."""

    human_score, agent_score = get_score(board)

    game_state = {
        "board": board,
        "current_player": current_player,
        "human_score": human_score,
        "agent_score": agent_score,
        "game_over": check_current_board_status(board),
        "search_depth": search_depth,
        "examined_nodes": examined_nodes
    }

    return jsonify(game_state)


@app.route("/make-move", methods=["POST"])
def move():
    """Handle the move making process."""
    global board
    global current_player
    global search_depth
    global examined_nodes

    # Kontrollerar om spelet redan är slut.
    if check_current_board_status(board):
        return jsonify({"error": "Game is over"}), 400

    # Hämtar information från frontend. omvandla till python objekt
    #om JSON saknas eller är ogiltig returneras None istället för att Flask automatiskt genererar ett HTTP-fel.
    data = request.get_json(silent=True)

    #kontrollerar alltså att data faktiskt är en dictionary
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request"}), 400

    row = data.get("row")
    column = data.get("column")

    # Kontrollerar koordinaternas datatyp.
    if type(row) != int or type(column) != int:
        return jsonify({"error": "Invalid coordinates"}), 400

    # Kontrollerar om draget är giltigt.
    if is_move_valid(board, row, column) == False:
        response = {
            "error": "Invalid move",
            "row": row,
            "column": column
        }
        return jsonify(response), 400

    # Uppdaterar spelbrädet.
    board = update_board(board, row, column, HUMAN_MOVE)


    #Call Agent and let it make a move :D
    
    #Check if the game is still running after human's move.
    if check_current_board_status(board) == False:

        #declare agent's turn.
        current_player = AGENT_MOVE

        #find the best move and store the search statistics.
        best_move, search_depth, examined_nodes = find_best_move(board)

        # Measure the agent's search time in terminal.
        start = time.perf_counter()

        best_move, search_depth, examined_nodes = find_best_move(board)

        elapsed_time = time.perf_counter() - start
        print("Agent search time:", elapsed_time, "seconds")

        #get coordinates of agent's bestest move.
        agent_row, agent_column = best_move

        #apply the agent's move on the board.
        board = update_board(board, agent_row, agent_column, AGENT_MOVE)

        #declare humans turn again.
        current_player = HUMAN_MOVE

    return game()


@app.route("/reset-game", methods=["POST"])
def reset_game():
    """Reset the game to its initial state."""
    global board
    global current_player
    global search_depth
    global examined_nodes

    board = create_board()
    current_player = HUMAN_MOVE
    search_depth = 0
    examined_nodes = 0

    return game()


@app.errorhandler(404)
def page_not_found(e):
    """ This function it the Error handler.

    Args:
        e: The HTTP 404 error raised by Flask.

    Returns:
        str: with error message
    """
    return "404- You lost baby gurl?", 404
    

if __name__ == "__main__":
    app.run(debug=True, port=8082)

