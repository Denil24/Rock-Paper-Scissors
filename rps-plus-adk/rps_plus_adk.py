"""
Rock–Paper–Scissors–Plus
AI Game Referee using Google ADK

NOTE:
- The agent + tools are the actual submission.
- The CLI loop at the bottom is ONLY for local testing.
"""

from typing import Dict, Literal
import random
from google.adk.agents import Agent


# ======================================================
# GAME STATE
# ======================================================
def create_initial_state() -> Dict:
    """
    Creates the initial game state.
    State persists across turns and is NOT stored only in prompts.
    """
    return {
        "round": 1,
        "user_score": 0,
        "bot_score": 0,
        "user_bomb_used": False,
        "bot_bomb_used": False,
        "game_over": False,
    }


# ======================================================
# TOOLS
# ======================================================
def validate_move(move: str, state: Dict) -> Dict:
    """
    Validates the user's move and enforces bomb constraints.
    """
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and state["user_bomb_used"]:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True}


def resolve_round(user_move: str, bot_move: str) -> Literal["user", "bot", "draw"]:
    """
    Determines the winner of a round.
    Pure logic only (no state mutation).
    """
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb" and bot_move != "bomb":
        return "user"

    if bot_move == "bomb" and user_move != "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock",
    }

    if rules[user_move] == bot_move:
        return "user"

    return "bot"


def update_game_state(
    state: Dict,
    user_move: str,
    bot_move: str,
    winner: str,
) -> Dict:
    """
    Updates scores, bomb usage, round count, and game termination.
    """

    if user_move == "bomb":
        state["user_bomb_used"] = True
    if bot_move == "bomb":
        state["bot_bomb_used"] = True

    if winner == "user":
        state["user_score"] += 1
    elif winner == "bot":
        state["bot_score"] += 1

    state["round"] += 1

    if state["round"] > 3:
        state["game_over"] = True

    return state


# ======================================================
# AGENT (SUBMISSION CORE)
# ======================================================
referee_agent = Agent(
    name="RPSPlusReferee",
    tools=[
        validate_move,
        resolve_round,
        update_game_state,
    ],
)


# ======================================================
# OPTIONAL CLI TEST LOOP (FOR LOCAL TESTING ONLY)
# ======================================================
if __name__ == "__main__":
    state = create_initial_state()

    print("Welcome to Rock–Paper–Scissors–Plus")
    print("Valid moves: rock, paper, scissors, bomb (once per game)")
    print("Best of 3 rounds\n")

    while not state["game_over"]:
        print(f"--- Round {state['round']} ---")
        user_move = input("Your move: ").strip().lower()

        validation = validate_move(user_move, state)
        if not validation["valid"]:
            print(f"Invalid move: {validation['reason']}")
            state["round"] += 1
            if state["round"] > 3:
                state["game_over"] = True
            print()
            continue

        bot_move = random.choice(["rock", "paper", "scissors", "bomb"])
        if bot_move == "bomb" and state["bot_bomb_used"]:
            bot_move = random.choice(["rock", "paper", "scissors"])

        winner = resolve_round(user_move, bot_move)
        state = update_game_state(state, user_move, bot_move, winner)

        print(f"You played: {user_move}")
        print(f"Bot played: {bot_move}")
        print(f"Round result: {winner}")
        print(f"Score → You: {state['user_score']} | Bot: {state['bot_score']}\n")

    print("Game Over!")
    if state["user_score"] > state["bot_score"]:
        print("Final Result: You win 🎉")
    elif state["bot_score"] > state["user_score"]:
        print("Final Result: Bot wins 🤖")
    else:
        print("Final Result: It's a draw 🤝")
