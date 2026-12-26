# Blockus Simulator

A engine that lets you build bots to play the game blokus. The engine gives you a set of all valid moves for your player, you write the stratergy to select the best one.

The current bots are
- random bot (random move)
- greedy bot (plays the biggest piece)
- shy bot (plays the smallest piece)
- corner bot (plays the piece which produces the most new corners)
- central corner bot (corner bot, but weighted towards the centre of the board and spread-out pieces)
- central greedy bot (greedy bot, but weighted towards the centre of the board)
- blocking bot (plays the move that removes the most potential corners from opponents, with central corner weighting)

some ideas to think about
- Does the best stratergy change with time?
- your success vs opponents demise (moves that block them are good!)

setup:

 1. clone repo
 2. set up virtual env outside of repo
 3. pip install flit
 4. flit install blokus -s

 5. create your own branch
 6. add a bot to the bot files
tidy code:
 - black .
 - isort ./src

## Running the bots

Play a single game between four bots (opens a matplotlib display):

```bash
python scripts/run_match.py                                   # default matchup
python scripts/run_match.py --bots CENTRAL_CORNER CORNER GREEDY RANDOM
python scripts/run_match.py --no-display                      # headless
```

Run a tournament and print a leaderboard (win rate, average score, and average
points behind the winner - 0.0 is perfect):

```bash
python scripts/rank_bots.py --games 50                        # all bots
python scripts/rank_bots.py --games 50 --bots CORNER CENTRAL_CORNER GREEDY RANDOM
```

If more than four bots are entered, a rotating window of four is used each game
so appearances even out across the roster.
