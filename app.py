from flask import Flask, request, jsonify
from flask_cors import CORS

from perception import Perception
from decision import Decision
from action import Action

# Initialize Flask
app = Flask(__name__)

# Enable frontend-backend communication
CORS(app)

# Initialize AI components
perception = Perception()
ai = Decision()
action = Action()


# Home route
@app.route("/")
def home():
    return "Tic-Tac-Toe AI Backend is Running!"


# AI move API
@app.route("/api/move", methods=["POST"])
def make_move():

    try:
        data = request.get_json()

        board = data["board"]

        # Perception: Convert board into numerical state
        state = perception.observe(board)

        # Decision: Select the best move
        move = ai.choose_move(state)

        # Action: Execute AI move
        if move is not None:
            action.execute(board, move, 'X')

        # Return updated board
        return jsonify({
            "board": board,
            "move": move
        })

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Invalid board data"
        }), 400


# Start Flask server
if __name__ == "__main__":
    app.run(debug=True)