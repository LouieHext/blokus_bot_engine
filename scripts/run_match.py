"""Play a single Blokus game between four bots and display it.

Example:
    python scripts/run_match.py
    python scripts/run_match.py --bots CENTRAL_CORNER CORNER GREEDY RANDOM
    python scripts/run_match.py --no-display
"""
# Python imports
import argparse

# Internal imports
from blokus.board import Board
from blokus.board_states import BoardStatesEnum
from blokus.bots.bot_enums import BotEnum
from blokus.game import Game
from blokus.player.player_factory import PlayerFactory


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Play a single Blokus game between four bots.")
    parser.add_argument(
        "--bots",
        nargs=4,
        default=["CENTRAL_CORNER", "CORNER", "GREEDY", "RANDOM"],
        choices=[bot.name for bot in BotEnum],
        metavar="BOT",
        help="Exactly four bots, by name, for RED BLUE GREEN YELLOW (default: CENTRAL_CORNER CORNER GREEDY RANDOM).",
    )
    parser.add_argument("--dimension", type=int, default=20, help="Board dimension (default: 20).")
    parser.add_argument("--no-display", action="store_true", help="Run without the matplotlib display.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    board = Board(dimension=args.dimension)
    colours = BoardStatesEnum.get_player_colours()
    bots = [BotEnum[name] for name in args.bots]

    players = [
        PlayerFactory.build_local_player_from_enum(board, colour, bot_enum)
        for colour, bot_enum in zip(colours, bots)
    ]

    rankings = Game(board, players, timeout=30).play_game(display=not args.no_display)

    print("\nFINAL RANKING:")
    for rank, player in enumerate(rankings, start=1):
        score = board.get_score_for_colour(player.colour)
        print(f"  {rank}. {type(player).__name__:<18} ({player.colour.name}) - score {score}")


if __name__ == "__main__":
    main()
