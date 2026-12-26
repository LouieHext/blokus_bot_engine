# Internal imports
from blokus.bots.central_weighting import CentralWeightMixin
from blokus.bots.corner_bot import CornerBot
from blokus.move import Move


class CentralCornerBot(CornerBot, CentralWeightMixin):
    """A CornerBot that weights its corner score towards the centre of the
    board and towards spread-out pieces.

    Reuses all of CornerBot's corner/origin tracking and simply scales the
    pure corner score by the location and span multipliers.
    """

    def _get_score_for_move(self, move: Move) -> float:
        corner_score = super()._get_score_for_move(move)
        return corner_score * self._location_multiplier(move) * self._span_multiplier(move)
