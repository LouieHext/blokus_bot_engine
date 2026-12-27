# Python imports
import random

from blokus.board import Board
from blokus.board_states import BoardStatesEnum
from blokus.move import Move

# Internal imports
from blokus.player.base_player import BasePlayer


class CornerBot(BasePlayer):
    """This bot plays to maximise the number of potential corners it opens up.
    The score for a move is the number of new corner "origins" it creates plus
    the size of the piece played, so ties lean towards larger pieces.
    """
    def __init__(self, board: Board, colour: BoardStatesEnum):
        # call super constructor
        super().__init__(board,colour)

        self._move_to_origin_idx_map = {}

    def select_best_move(self, moves: list[Move]) -> Move:
        """Selects the move with the highest score.

        Args:
            moves (list[Move]): moves to select from

        Returns:
            Move: highest scoring move (ties broken randomly)
        """
        self._update_origin_dict(moves)

        # return the move that has the most potential new origins
        random.shuffle(moves)
        best_move = max(moves, key=self._get_score_for_move)
        return best_move

    def _get_score_for_move(self, move: Move):
        num_origings = len(self._move_to_origin_idx_map[move])
        size_of_move = len(move.idxs)
        return num_origings + size_of_move

    def _update_origin_dict(self, moves: list[Move]):
        # remove any stored infomation from now invalid moves
        self._tidy_up_dictionaries(moves)


        # check if latest moves impacted current valid moves
        for move in moves:
            # move is new, calculate its corner score
            if move not in self._move_to_origin_idx_map:
                self._calculate_new_origings_for_move(move)
                continue

            # move has been seen before, update its score
            self._update_origings_for_move(move)

        
    def _tidy_up_dictionaries(self,moves: list[Move]):
        # remove any keys that are not in the moves list
        keys_to_remove = [key for key in self._move_to_origin_idx_map if key not in moves]
        for key in keys_to_remove:
            del self._move_to_origin_idx_map[key]

    def _update_origings_for_move(self, move: Move):
        self._move_to_origin_idx_map[move] = [idx_pair for idx_pair in self._move_to_origin_idx_map[move] if not self.board.idx_pair_occupied(idx_pair)]


    def _calculate_new_origings_for_move(self,move: Move):
        # find corners of move piece. only the board array is needed here, so
        # use the lightweight scratch board rather than a full simulation
        future_board = self.board.create_scratch_board_from_move(move)
        
        corners_of_move = [idx_pair for idx_pair in move.idxs if future_board._check_if_idx_is_corner_of_colour(idx_pair,self.colour)]
        # find potential origins for new moves
        origins_of_move = []
        for corner in corners_of_move:
            origins_of_move += future_board._get_valid_origins_from_corner(corner, self.colour)
        origins_of_move = list(set(origins_of_move))
        
        # update ofigin map
        self._move_to_origin_idx_map[move] = origins_of_move
