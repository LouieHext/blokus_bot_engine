# Blockus Simulator

A engine that lets you build bots to play the game blokus. The engine gives you a set of all valid moves for your player, you write the stratergy to select the best one.

The current bots are
- random bot (random move)
- greedy bot (plays the biggest piece)
- corner bot (plays the piece which produces the most new corners)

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
