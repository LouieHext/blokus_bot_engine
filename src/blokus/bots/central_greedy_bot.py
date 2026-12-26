# Python imports
import random

# Internal imports
from blokus.bots.central_weighting import CentralWeightMixin
from blokus.bots.greedy_bot import GreedyBot
from blokus.move import Move


class CentralGreedyBot(GreedyBot, CentralWeightMixin):
    """A greedy bot that still favours large pieces but pulls them towards the
    centre of the board.

    The score is ``size * location_multiplier`` - the span term is deliberately
    omitted as a greedy strategy already rewards large (and so spread) pieces.
    """

    def select_best_move(self, moves: list[Move]) -> Move:
        """Selects the largest move, weighted towards the centre of the board.

        Args:
            moves (list[Move]): moves to select from

        Returns:
            Move: highest scoring move (ties broken randomly)
        """
        random.shuffle(moves)
        return max(moves, key=lambda move: len(move.idxs) * self._location_multiplier(move))
