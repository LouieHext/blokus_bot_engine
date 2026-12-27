# Blokus Simulator

Blokus is a tile-placement game where each of four players takes turns laying down pieces of their colour on a shared 20x20 grid. Every new piece must touch a corner of one of your existing pieces but never a flat edge, and the goal is to place as many of your squares as possible before everyone runs out of moves.

This is an engine for building bots to play Blokus. The engine hands your bot the set of all valid moves; you write the strategy that picks the best one.

![An example finished game](assets/example_board.png)

*A finished game — blocking (red) vs central corner (blue) vs corner (green) vs central greedy (yellow).*

## Strategies

Several bots are included, building up from simple baselines to the strongest:

- **Baselines** — play randomly (`RANDOM`), always play the largest piece (`GREEDY`), or always the smallest (`SHY`).
- **Corners** — corners are future placement opportunities, so play the move that opens up the most new corners (`CORNER`). Variants also bias towards the centre of the board and spread-out pieces (`CENTRAL_CORNER`, and `CENTRAL_GREEDY` for the greedy equivalent).
- **Blocking** — take away as many of the opponents' potential corners as possible while still developing your own position (`BLOCKING`).
- **Mobility** — corners are only a proxy for how many moves you can make. Later in the game, simulate your best candidate moves and keep the one that leaves you with the most actual legal moves (`MOBILITY`).

**Best bot so far: `BLOCKING_MOBILITY`** — it blocks opponents while developing through the opening, then switches to maximising its own mobility in the end game, combining the two strongest ideas.

A note on testing: weak bots (`RANDOM`, `SHY`) skew tournaments by handing space to aggressive opponents, so bots are best compared on a field of the stronger strategies.

## Things to explore

- Does the best strategy change as the game goes on?
- Your gain vs your opponents' loss — a move that blocks an opponent can be worth more than one that only helps you.

## Setup

Requires Python 3.10+. With [uv](https://docs.astral.sh/uv/):

```bash
git clone https://github.com/LouieHext/blokus_bot_engine.git
cd blokus_bot_engine
uv venv                       # create a .venv in the repo
uv pip install -e ".[dev]"    # install blokus (editable) + dev tools
```

Or with plain `pip` in a virtual environment:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

Then run the scripts with `uv run python scripts/...` (uv) or just `python scripts/...` (activated venv).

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
python scripts/rank_bots.py --games 200                                                    # every bot
python scripts/rank_bots.py --games 200 --bots CORNER CENTRAL_CORNER BLOCKING MOBILITY BLOCKING_MOBILITY   # strong field only
```
