import tkinter as tk

from core.state import GameState
from ui.gui import TicTacToeGUI


def main() -> None:
    root = tk.Tk()
    game = GameState()
    TicTacToeGUI(root, game)
    root.mainloop()


if __name__ == "__main__":
    main()
