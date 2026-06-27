import random
from model import GameState
from model import Cell

class AiPlayer:

    game_state: GameState = None

    def __init__(self, game_State: GameState):
        self.game_state = game_State

    # initial, randomly chooses
    def _random_move(self) -> Cell:
        empty_cells = self.game_state.get_empty_cells()
        move = random.choice(empty_cells)
        return move

    def get_move(self) -> Cell:
        return self._random_move()

