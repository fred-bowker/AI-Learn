# player 1 allways goes first
import ai_player
from model import GameState
from model import Player
from ai_player import AiPlayer

class Logic:

    ai_player: AiPlayer = None
    game_state: GameState = None

    def __init__(self, game_State: GameState):
        self.game_state = game_State
        self.ai_player = AiPlayer(self.game_state)

    def _has_won(self, player: Player) -> bool:
        possible_win_lines = self.game_state.get_possible_win_lines()
        for possible_win_line in possible_win_lines:
            if possible_win_line[0] == player and possible_win_line[1] == player and possible_win_line[2] == player:
                return True
        return False

    # returns true if after the move the player has won
    def human_player_move(self, row: int, col: int) -> bool:
        self.game_state.set_player(Player.X_Human)
        self.game_state.update_board(row, col)
        return self._has_won(Player.X_Human)

    def ai_player_move(self) -> bool:
        self.game_state.set_player(Player.O_AI)
        move = self.ai_player.get_move()
        self.game_state.update_board(move.row, move.col)
        return self._has_won(Player.O_AI)