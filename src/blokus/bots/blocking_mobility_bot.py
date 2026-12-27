# Python imports
import random

# Internal imports
from blokus.board import Board
from blokus.board_states import BoardStatesEnum
from blokus.bots.blocking_bot import BlockingBot
from blokus.move import Move


class BlockingMobilityBot(BlockingBot):
    """Combines the blocking and mobility strategies.

    For most of the game it plays like the blocking bot: it develops towards the
    centre (via the central corner score) while taking away opponents' potential
    corners. Once the board fills up and few moves remain, it switches to directly
    maximising its own mobility - simulating its top candidate moves and keeping
    the one that leaves it the most legal moves - while still rewarding moves that
    block opponents and place area.
    """

    def __init__(
        self,
        board: Board,
        colour: BoardStatesEnum,
        mobility_threshold: int = 120,
        shortlist_size: int = 12,
        w_moves: float = 1.0,
        w_area: float = 2.0,
        w_block: float = 8.0,
        w_dev: float = 1.0,
    ):
        super().__init__(board, colour, w_block=w_block, w_dev=w_dev)
        self._mobility_threshold = mobility_threshold
        self._shortlist_size = shortlist_size
        self._w_moves = w_moves
        self._w_area = w_area

    def select_best_move(self, moves: list[Move]) -> Move:
        """Selects the best move, blocking through the opening and switching to
        mobility maximisation in the end game.

        Args:
            moves (list[Move]): moves to select from

        Returns:
            Move: selected move
        """
        self._update_origin_dict(moves)
        random.shuffle(moves)
        opponent_origins = self._get_opponent_origin_cells()

        # opening / midgame: block opponents while developing (blocking bot score)
        if len(moves) >= self._mobility_threshold:
            return max(moves, key=lambda move: self._blended_score(move, opponent_origins))

        # end game: simulate the most promising moves and keep the most mobile
        shortlist = sorted(
            moves, key=lambda move: self._blended_score(move, opponent_origins), reverse=True
        )[: self._shortlist_size]
        return max(shortlist, key=lambda move: self._endgame_score(move, opponent_origins))

    def _endgame_score(self, move: Move, opponent_origins: set[tuple[int]]) -> float:
        future_board = self.board.simulate_move(move)
        mobility = future_board.count_valid_moves_for_colour(self.colour)
        corners_removed = len(opponent_origins.intersection(move.idxs))
        return self._w_moves * mobility + self._w_area * len(move.idxs) + self._w_block * corners_removed
