import tkinter as tk

import time
from logic import Logic
from model import GameState
from model import Player

game_state = GameState(Player.X_Human)
logic = Logic(game_state)

window = tk.Tk()
window.title("Noughts and Crosses")

buttons = []
for row in range(3):
    button_row = []
    for col in range(3):
        button = tk.Button(window, text="", width=6, height=3,
                          command=lambda r=row, c=col: click(r, c))
        button.grid(row=row, column=col)
        button_row.append(button)
    buttons.append(button_row)

def click(row, col):
    if game_state.cell_not_empty(row, col):
        return

    has_won = logic.human_player_move(row, col)
    update_board()
    if has_won == True:


    logic.ai_player_move()
    update_board()

def update_board():
    for row in range(3):
        for col in range(3):
            cell_state = game_state.board[row][col]
            if cell_state is not None:
                text = "X" if cell_state == Player.X_Human else "0"
                buttons[row][col].config(text=text)

window.mainloop()