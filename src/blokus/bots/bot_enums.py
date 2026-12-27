# Python Imports
from enum import Enum

from blokus.bots.greedy_bot import GreedyBot
from blokus.bots.random_bot import RandomBot
from blokus.bots.shy_bot import ShyBot

from blokus.player.base_player import BasePlayer

from blokus.bots.corner_bot import CornerBot
from blokus.bots.central_corner_bot import CentralCornerBot
from blokus.bots.central_greedy_bot import CentralGreedyBot
from blokus.bots.blocking_bot import BlockingBot
from blokus.bots.mobility_bot import MobilityBot
from blokus.bots.blocking_mobility_bot import BlockingMobilityBot

class BotEnum(Enum):
    def __init__(self, cls: BasePlayer):
        self.cls = cls

    RANDOM = RandomBot
    GREEDY = GreedyBot
    SHY = ShyBot
    CORNER = CornerBot
    CENTRAL_CORNER = CentralCornerBot
    CENTRAL_GREEDY = CentralGreedyBot
    BLOCKING = BlockingBot
    MOBILITY = MobilityBot
    BLOCKING_MOBILITY = BlockingMobilityBot
