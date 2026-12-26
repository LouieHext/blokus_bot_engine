"""Run a Blokus tournament between a set of bots and report their stats.

Blokus is always a 4-player game. Given a list of bots:
  * exactly 4   -> they play head to head
  * more than 4 -> a rotating window of 4 is used each game so appearances
                   even out across the roster
  * fewer than 4 -> the list is repeated to fill the 4 seats

Each game the 4 entrants are shuffled across the colours (RED/BLUE/GREEN/YELLOW)
to remove any turn-order bias, a fresh board and fresh bot instances are built,
and the game is played with display off.

Example:
    python scripts/rank_bots.py --games 10
    python scripts/rank_bots.py --games 50 --bots CORNER CENTRAL_CORNER GREEDY RANDOM
"""
# Python imports
import argparse
import contextlib
import io
import random
import time
from collections import defaultdict

# Internal imports
from blokus.board import Board
from blokus.board_states import BoardStatesEnum
from blokus.bots.bot_enums import BotEnum
from blokus.game import Game
from blokus.player.player_factory import PlayerFactory


def _entrants_for_game(bots: list[BotEnum], game_idx: int) -> list[BotEnum]:
    """Picks the 4 bots that play in a given game.

    Uses a rotating window so that over many games every bot in the roster
    plays a roughly equal number of games.
    """
    offset = (game_idx * 4) % len(bots)
    return [bots[(offset + seat) % len(bots)] for seat in range(4)]


def play_single_game(entrants: list[BotEnum], dimension: int) -> dict[BotEnum, int]:
    """Plays one game and returns the final score for each entrant.

    The 4 entrants are randomly assigned to the 4 colours.
    """
    board = Board(dimension=dimension)
    colours = BoardStatesEnum.get_player_colours()
    seating = entrants[:]
    random.shuffle(seating)

    players = [
        PlayerFactory.build_local_player_from_enum(board, colour, bot_enum)
        for colour, bot_enum in zip(colours, seating)
    ]
    # play_game prints the final score unconditionally - swallow it so the
    # tournament output is just the leaderboard.
    with contextlib.redirect_stdout(io.StringIO()):
        Game(board, players, timeout=30).play_game(display=False)

    return {bot_enum: board.get_score_for_colour(colour) for colour, bot_enum in zip(colours, seating)}


def run_tournament(bots: list[BotEnum], num_games: int, dimension: int) -> dict:
    """Runs the tournament and aggregates per-bot statistics."""
    stats = defaultdict(lambda: {"games": 0, "wins": 0, "total_score": 0, "total_gap": 0})

    for game_idx in range(num_games):
        entrants = _entrants_for_game(bots, game_idx)
        scores = play_single_game(entrants, dimension)
        winning_score = max(scores.values())

        for bot_enum, score in scores.items():
            record = stats[bot_enum]
            record["games"] += 1
            record["total_score"] += score
            record["total_gap"] += winning_score - score
            if score == winning_score:
                record["wins"] += 1

    return stats


def print_leaderboard(stats: dict) -> None:
    """Prints a leaderboard sorted by win rate then score gap."""
    rows = []
    for bot_enum, record in stats.items():
        games = record["games"]
        rows.append(
            {
                "name": bot_enum.name,
                "games": games,
                "win_rate": record["wins"] / games,
                "avg_score": record["total_score"] / games,
                "avg_gap": record["total_gap"] / games,
            }
        )

    rows.sort(key=lambda r: (-r["win_rate"], r["avg_gap"]))

    header = f"{'BOT':<16}{'GAMES':>7}{'WIN %':>9}{'AVG SCORE':>12}{'AVG GAP':>10}"
    print(header)
    print("-" * len(header))
    for r in rows:
        print(
            f"{r['name']:<16}{r['games']:>7}{r['win_rate'] * 100:>8.1f}%"
            f"{r['avg_score']:>12.2f}{r['avg_gap']:>10.2f}"
        )
    print("\n(AVG GAP = average points behind the game's winner; 0.0 is perfect.)")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a Blokus bot tournament.")
    parser.add_argument("--games", type=int, default=10, help="Number of games to play (default: 10).")
    parser.add_argument(
        "--bots",
        nargs="+",
        default=[bot.name for bot in BotEnum],
        choices=[bot.name for bot in BotEnum],
        help="Bots to enter, by name (default: all).",
    )
    parser.add_argument("--dimension", type=int, default=20, help="Board dimension (default: 20).")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bots = [BotEnum[name] for name in args.bots]

    print(f"Running {args.games} game(s) with: {', '.join(b.name for b in bots)}\n")
    start = time.perf_counter()
    stats = run_tournament(bots, args.games, args.dimension)
    elapsed = time.perf_counter() - start

    print_leaderboard(stats)
    print(f"\nPlayed {args.games} game(s) in {elapsed:.2f}s ({elapsed / args.games:.2f}s per game).")


if __name__ == "__main__":
    main()
