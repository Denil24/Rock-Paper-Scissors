# Rock–Paper–Scissors–Plus (AI Game Referee)

## Overview
This project implements a minimal AI referee for a Rock–Paper–Scissors–Plus game using **Google ADK**.  
The system enforces game rules, validates user input, tracks state across turns, and automatically ends the game after three rounds.

In addition to the core agent and tools, a lightweight Flask backend and browser-based UI are included to demonstrate how the logic can be integrated into a real product flow.

---

## Game Rules
- Best of 3 rounds
- Valid moves: rock, paper, scissors, bomb
- Bomb can be used only once per player per game
- Bomb beats all other moves
- Bomb vs bomb results in a draw
- Invalid input wastes the round
- Game ends automatically after round 3

---

## Architecture
The project is structured with a clear separation of concerns:

### Game Logic (Core)
- Implemented in `rps_plus_adk.py`
- Includes explicit tools:
  - `validate_move` – input validation and bomb constraint
  - `resolve_round` – pure game logic
  - `update_game_state` – state mutation and termination
- Game state is stored externally in a structured Python dictionary and persists across turns.

### Agent
- A Google ADK `Agent` acts as the referee
- The agent uses tools for validation and state mutation
- No game state is stored in prompts

### Backend
- A minimal Flask backend (`backend.py`) exposes:
  - `/move` – play a round
  - `/reset` – reset the game
- State is enforced server-side to guarantee correctness.

### UI
- Simple HTML, CSS, and JavaScript (no frameworks)
- Stateless frontend that communicates with the backend via JSON
- Backend responses are formatted into a human-readable game view.

---

## Tradeoffs
- Game state is stored in memory (single-session demo)
- Bot strategy is random and not optimized
- UI is intentionally minimal to keep focus on logic and correctness

---

## Future Improvements
- Per-user session state
- Smarter bot strategy
- Round history display
- Dark mode and accessibility improvements
- Automated tests for backend logic

---

## How to Run
1. Install dependencies:
pip install -r requirements.txt


2. Start the backend:


python backend.py


3. Open in browser:


http://127.0.0.1:5000



## Folder Structure


rps-plus-adk/
├── rps_plus_adk.py
├── backend.py
├── templates/
│ └── index.html
├── static/
│ ├── script.js
│ └── style.css
├── requirements.txt
└── README.md

Output
<img width="989" height="970" alt="image" src="https://github.com/user-attachments/assets/6de62ac2-8d24-4dc9-8642-32c547ff3cfd" />
