# Internal imports
from blokus.move import Move


class CentralWeightMixin:
    """Mixin providing multipliers that bias a move's score towards the
    centre of the board and towards pieces that span a large area.

    Relies on the host class exposing ``self.board`` (as ``BasePlayer`` does).
    """

    def _location_multiplier(self, move: Move) -> float:
        """Favours moves closer to the centre of the board.

        Returns a value in (0, 1]: 1 at the centre, decreasing towards the edges.
        """
        center = (self.board.dimension // 2, self.board.dimension // 2)
        distance_from_center = min(
            ((center[0] - idx[0]) ** 2 + (center[1] - idx[1]) ** 2) ** 0.5 for idx in move.idxs
        )
        return 1 - (distance_from_center / self.board.dimension) ** 2

    def _span_multiplier(self, move: Move) -> float:
        """Favours moves that spread out across the board."""
        x_coords = [idx[0] for idx in move.idxs]
        y_coords = [idx[1] for idx in move.idxs]
        span_of_move = max(x_coords) - min(x_coords) + max(y_coords) - min(y_coords)
        return 1 + (span_of_move / 10) ** 0.5
