from enum import Enum
from typing import List
from typing import Tuple

# 0 is allways
class Player(Enum):
    X_Human = 1
    O_AI = 2

class Cell:

    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col

class GameState:
    
    # array of 3 rows
    board = [
            [None, None, None],
            [None, None, None],
            [None, None, None]
            ]

    # crosses allways go first
    current_player: Player = None

    # Pass in the player that makes the first move
    def __init__(self, first_player: Player):
        self.current_player = first_player

    def cell_not_empty(self, row: int, col: int) -> bool:
        return self.board[row][col] is not None

    def update_board(self, row: int, col: int):
        self.board[row][col] =  self.current_player

    def set_player(self, player: Player):
        self.current_player = player

    # returns all possible win lines, these are tuples
    def get_possible_win_lines(self) -> List[Tuple[Player | None, Player | None, Player | None]]:
        rows = [
            (self.board[0][0],self.board[0][1],self.board[0][2]),
            (self.board[1][0], self.board[1][1], self.board[1][2]),
            (self.board[2][0], self.board[2][1], self.board[2][2])
                ]
        cols = [
            (self.board[0][0], self.board[1][0], self.board[2][0]),
            (self.board[0][0], self.board[1][1], self.board[2][1]),
            (self.board[2][0], self.board[2][1], self.board[2][2])
                ]
        diagonals = [
            (self.board[0][0], self.board[1][1], self.board[2][2]),
            (self.board[0][2], self.board[1][1], self.board[2][0])
        ]

        return rows + cols + diagonals

    def get_empty_cells(self) -> List[Cell]:
        empty_cells = []
        for row in range(3):
            for col in range(3):
                if self.board[row][col] is None:
                    empty_cells.append(Cell(row, col))
        return empty_cells