from flask import Flask, render_template, request, jsonify

from rps_plus_adk import (
    create_initial_state,
    validate_move,
    resolve_round,
    update_game_state,
    choose_bot_move,
)

app = Flask(__name__)

# ------------------------------------------------------
# In-memory game state (single-session demo)
# ------------------------------------------------------
state = create_initial_state()


# ------------------------------------------------------
# UI
# ------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


# ------------------------------------------------------
# Play Move
# ------------------------------------------------------
@app.route("/move", methods=["POST"])
def play_move():
    global state

    if state["game_over"]:
        return jsonify({
            "message": "Game already over",
            "state": state
        })

    data = request.get_json()
    user_move = data.get("move", "").lower()

    validation = validate_move(user_move, state)
    if not validation["valid"]:
        state["round"] += 1
        if state["round"] > 3:
            state["game_over"] = True

        return jsonify({
            "error": validation["reason"],
            "state": state
        })

    # Intelligent bot move
    bot_move = choose_bot_move(state)

    winner = resolve_round(user_move, bot_move)
    state = update_game_state(state, user_move, bot_move, winner)

    return jsonify({
        "round": state["round"] - 1,
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": winner,
        "state": state
    })


# ------------------------------------------------------
# Reset Game
# ------------------------------------------------------
@app.route("/reset", methods=["POST"])
def reset_game():
    global state
    state = create_initial_state()
    return jsonify({
        "message": "Game reset successfully",
        "state": state
    })


# ------------------------------------------------------
# Run
# ------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
