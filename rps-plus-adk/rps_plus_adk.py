"""
Rock–Paper–Scissors–Plus
AI Game Referee (Google ADK)

Core game logic + agent + intelligent bot strategy.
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
    State persists across turns and is NOT stored in prompts.
    """
    return {
        "round": 1,
        "user_score": 0,
        "bot_score": 0,
        "user_bomb_used": False,
        "bot_bomb_used": False,
        "game_over": False,
        "user_move_history": [],  # Track user behavior
    }


# ======================================================
# TOOLS / GAME LOGIC
# ======================================================
def validate_move(move: str, state: Dict) -> Dict:
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and state["user_bomb_used"]:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True}


def resolve_round(user_move: str, bot_move: str) -> Literal["user", "bot", "draw"]:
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
    Mutates game state after each round.
    """

    # Track user behavior
    state["user_move_history"].append(user_move)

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
# ADVANCED BOT STRATEGY
# ======================================================
def choose_bot_move(state: Dict) -> str:
    """
    Intelligent bot strategy:
    - Counters repeated user patterns
    - Uses bomb strategically in final round if losing
    - Falls back to safe random play
    """

    counters = {
        "rock": "paper",
        "paper": "scissors",
        "scissors": "rock",
    }

    history = state["user_move_history"]

    # Pattern detection: counter repeated move
    if len(history) >= 2 and history[-1] == history[-2]:
        return counters.get(history[-1], "rock")

    # Strategic bomb usage: final round & losing
    if (
        not state["bot_bomb_used"]
        and state["round"] == 3
        and state["bot_score"] < state["user_score"]
    ):
        return "bomb"

    # Safe fallback
    return random.choice(["rock", "paper", "scissors"])


# ======================================================
# AGENT
# ======================================================
# NOTE:
# This agent is designed to run inside an ADK-managed conversational loop.
# Backend/UI layers are demonstration-only; all correctness lives here.
referee_agent = Agent(
    name="RPSPlusReferee",
    tools=[
        validate_move,
        resolve_round,
        update_game_state,
    ],
)
