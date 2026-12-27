# Blockus Simulator

Blokus is a tile-placement game where each of the four players takes turns laying down pieces of their colour on a shared 20x20 grid. Every new piece must touch a corner of one of your existing pieces but never a flat edge, and the goal is to place as many of your squares as possible before everyone runs out of moves.

A engine that lets you build bots to play the game blokus. The engine gives you a set of all valid moves for your player, you write the stratergy to select the best one.

![An example finished game](assets/example_board.png)

*A finished game — blocking (red) vs central corner (blue) vs corner (green) vs central greedy (yellow).*

The current bots are
- **random** — plays a random valid move.
- **greedy** — always plays the largest piece it can.
- **shy** — always plays the smallest piece it can.
- **corner** — plays the move that opens up the most new corners (future placement options), favouring larger pieces on ties.
- **central corner** — the corner bot, but biased towards the centre of the board and towards spread-out pieces.
- **central greedy** — the greedy bot, but biased towards the centre of the board.
- **blocking** — plays the move that takes away the most potential corners from its opponents, with central-corner weighting so it still builds its own position.
- **mobility** — opens with the central corner strategy, then once the board fills up switches to simulating its top candidate moves and keeping the one that leaves it the most legal moves (corners are only a proxy; later on it counts moves directly).
- **blocking + mobility** — combines the two strongest ideas: it blocks opponents while developing through the opening, then switches to maximising its own remaining moves in the end game. One of the top performers in testing.

some ideas to think about
- Does the best stratergy change with time?
- your success vs opponents demise (moves that block them are good!)

## Setup

This project uses [uv](https://docs.astral.sh/uv/).

```bash
git clone git@github.com:LouieHext/blokus_bot_engine.git
cd blokus_bot_engine
uv venv                       # create a .venv in the repo
uv pip install -e ".[dev]"    # install blokus (editable) + dev tools
```

Run anything through the environment with `uv run`, e.g. `uv run python scripts/run_match.py`.

## Adding a bot

1. Create your own branch.
2. Add a bot class under `src/blokus/bots/` and register it in `BotEnum` (`src/blokus/bots/bot_enums.py`).
3. Format before committing:

```bash
uv run black .
uv run isort ./src
```

## Running the bots

Two helper scripts live in `scripts/`.

**`run_match.py`** plays a single four-bot game and draws it with matplotlib,
updating after every turn and printing the final ranking. The four bot names map
to the RED, BLUE, GREEN and YELLOW players in order.

```bash
python scripts/run_match.py                                   # default matchup
python scripts/run_match.py --bots BLOCKING CENTRAL_CORNER CORNER GREEDY
python scripts/run_match.py --no-display                      # headless, prints the result only
```

**`rank_bots.py`** runs a tournament of many games and prints a leaderboard with
each bot's win rate, average score, and average points behind the game's winner
(0.0 means it always wins). If more than four bots are entered, a rotating window
of four plays each game so appearances even out across the roster; seating is
shuffled every game to remove turn-order bias.

```bash
python scripts/rank_bots.py --games 100                       # all bots
python scripts/rank_bots.py --games 100 --bots CORNER CENTRAL_CORNER GREEDY RANDOM
```
