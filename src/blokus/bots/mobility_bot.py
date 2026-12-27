# Python imports
import random

# Internal imports
from blokus.board import Board
from blokus.board_states import BoardStatesEnum
from blokus.bots.central_corner_bot import CentralCornerBot
from blokus.move import Move


class MobilityBot(CentralCornerBot):
    """This bot uses the central corner strategy to open the game, then switches
    to maximising its actual mobility once the board starts to fill up.

    Corners are a cheap proxy for how many moves a placement opens up. Later in
    the game it is worth measuring mobility directly: for each candidate the bot
    plays it on a simulated board and counts how many legal moves it would have
    left, picking the move that keeps the most options open (blended with piece
    size so it still scores).

    Simulating every candidate is expensive, so the mobility search only kicks in
    once the number of available moves drops below `mobility_threshold`, and even
    then only the most promising `shortlist_size` moves (by corner score) are
    simulated. Tuning showed the mobility search helps once past the opening but
    hurts if used from the very first move, hence the threshold.
    """

    def __init__(
        self,
        board: Board,
        colour: BoardStatesEnum,
        mobility_threshold: int = 120,
        shortlist_size: int = 12,
        w_moves: float = 1.0,
        w_area: float = 2.0,
    ):
        super().__init__(board, colour)
        self._mobility_threshold = mobility_threshold
        self._shortlist_size = shortlist_size
        self._w_moves = w_moves
        self._w_area = w_area

    def select_best_move(self, moves: list[Move]) -> Move:
        """Selects the best move, using corner scoring until the end game and
        direct mobility scoring once few moves remain.

        Args:
            moves (list[Move]): moves to select from

        Returns:
            Move: selected move
        """
        # populate the origin cache used by the corner score
        self._update_origin_dict(moves)
        random.shuffle(moves)

        # not the end game yet: fall back to the central corner strategy
        if len(moves) >= self._mobility_threshold:
            return max(moves, key=self._get_score_for_move)

        # end game: simulate the most promising moves and keep the most mobile
        shortlist = sorted(moves, key=self._get_score_for_move, reverse=True)[: self._shortlist_size]
        return max(shortlist, key=self._mobility_score)

    def _mobility_score(self, move: Move) -> float:
        future_board = self.board.simulate_move(move)
        mobility = future_board.count_valid_moves_for_colour(self.colour)
        return self._w_moves * mobility + self._w_area * len(move.idxs)
