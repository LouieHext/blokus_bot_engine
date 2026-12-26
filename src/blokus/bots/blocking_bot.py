# Python imports
import random

# Internal imports
from blokus.board import Board
from blokus.board_states import BoardStatesEnum
from blokus.bots.central_corner_bot import CentralCornerBot
from blokus.move import Move


class BlockingBot(CentralCornerBot):
    """This bot plays to remove as many potential corners from its opponents as
    possible, while still developing its own position.

    An opponent's "corners" are its origin cells (see Board.get_origins_for_colour).
    A player's move can only remove an opponent origin by occupying that cell - it
    is our colour, so it cannot change the opponent's diagonal/adjacency relations
    and cannot open new origins for them. So the number of opponent corners a move
    removes is simply how many opponent origin cells the move lands on.

    The final score blends this blocking value with the inherited central corner
    development score so the bot still builds towards the centre when there is
    nothing useful to block.
    """

    def __init__(
        self,
        board: Board,
        colour: BoardStatesEnum,
        w_block: float = 8.0,
        w_dev: float = 1.0,
    ):
        super().__init__(board, colour)
        self._w_block = w_block
        self._w_dev = w_dev

    def select_best_move(self, moves: list[Move]) -> Move:
        """Selects the move with the highest blended blocking/development score.

        Args:
            moves (list[Move]): moves to select from

        Returns:
            Move: highest scoring move (ties broken randomly)
        """
        # populate the origin cache used by the inherited development score
        self._update_origin_dict(moves)

        # opponent origin cells, computed once for the turn
        opponent_origins = self._get_opponent_origin_cells()

        random.shuffle(moves)
        return max(moves, key=lambda move: self._blended_score(move, opponent_origins))

    def _blended_score(self, move: Move, opponent_origins: set[tuple[int]]) -> float:
        corners_removed = len(opponent_origins.intersection(move.idxs))
        development = self._get_score_for_move(move)
        return self._w_block * corners_removed + self._w_dev * development

    def _get_opponent_origin_cells(self) -> set[tuple[int]]:
        opponents = [colour for colour in BoardStatesEnum.get_player_colours() if colour != self.colour]
        opponent_origins = set()
        for opponent in opponents:
            opponent_origins.update(self.board.get_origins_for_colour(opponent))
        return opponent_origins
