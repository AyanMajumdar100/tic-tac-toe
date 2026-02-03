import tkinter as tk
from tkinter import messagebox

from core.errors import InvalidMoveError
from core.state import GameState


class TicTacToeGUI:
    """
    Midnight dark-mode Tkinter GUI for Tic-Tac-Toe.
    """

    BG = "#020617"
    PANEL = "#0f172a"
    CELL = "#1e293b"
    CELL_HOVER = "#334155"
    TEXT = "#e5e7eb"
    X_COLOR = "#38bdf8"
    O_COLOR = "#f472b6"
    RESET = "#7c3aed"
    RESET_HOVER = "#6d28d9"

    def __init__(self, root: tk.Tk, game: GameState) -> None:
        self.root = root
        self.game = game
        self.buttons: list[list[tk.Button]] = []

        self.root.title("Tic Tac Toe")
        self.root.configure(bg=self.BG)

        self.status = tk.StringVar(value=f"Player {self.game.current_player}'s turn")

        self._build_ui()

    # UI

    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg=self.BG, padx=100, pady=25)
        container.pack()

        title = tk.Label(
            container,
            text="TIC  TAC  TOE",
            font=("Segoe UI", 36, "bold"),
            fg=self.TEXT,
            bg=self.BG,
        )
        title.pack(pady=(0, 20))

        board = tk.Frame(container, bg=self.PANEL, padx=15, pady=15)
        board.pack()

        for r in range(3):
            row: list[tk.Button] = []
            for c in range(3):
                btn = tk.Button(
                    board,
                    text="",
                    width=6,
                    height=2,
                    font=("Segoe UI", 30, "bold"),
                    bg=self.CELL,
                    fg=self.TEXT,
                    relief="flat",
                    activebackground=self.CELL_HOVER,
                    command=lambda r=r, c=c: self._handle_click(r, c),
                )
                btn.grid(row=r, column=c, padx=8, pady=8)
                self._hover(btn, self.CELL_HOVER, self.CELL)
                row.append(btn)
            self.buttons.append(row)

        status_lbl = tk.Label(
            container,
            textvariable=self.status,
            font=("Segoe UI", 13),
            fg=self.TEXT,
            bg=self.BG,
            pady=15,
        )
        status_lbl.pack()

        reset_btn = tk.Button(
            container,
            text="RESET GAME",
            font=("Segoe UI", 20, "bold"),
            bg=self.RESET,
            fg="white",
            relief="flat",
            padx=40,
            pady=14,
            command=self._reset,
        )
        reset_btn.pack(pady=10)
        self._hover(reset_btn, self.RESET_HOVER, self.RESET)

    # EVENT HANDLER

    def _handle_click(self, row: int, col: int) -> None:
        if self.game.board_snapshot()[row][col]:
            return

        try:
            self.game.make_move(row, col)
        except InvalidMoveError:
            return

        self._render()

        if self.game.winner:
            self.status.set(f"Player {self.game.winner} wins!")
            self._disable_board()
            messagebox.showinfo("Game Over", f"Player {self.game.winner} wins!")
            return

        if self.game.is_draw():
            self.status.set("It's a draw!")
            self._disable_board()
            messagebox.showinfo("Game Over", "It's a draw!")
            return

        self.status.set(f"Player {self.game.current_player}'s turn")

    # HELPERS

    def _render(self) -> None:
        board = self.game.board_snapshot()
        for r in range(3):
            for c in range(3):
                value = board[r][c]
                if value:
                    color = self.X_COLOR if value == "X" else self.O_COLOR
                    self.buttons[r][c].config(text=value, fg=color)

    def _disable_board(self) -> None:
        for row in self.buttons:
            for btn in row:
                btn.config(state=tk.DISABLED)

    def _reset(self) -> None:
        self.game = GameState()
        self.status.set(f"Player {self.game.current_player}'s turn")
        for row in self.buttons:
            for btn in row:
                btn.config(text="", fg=self.TEXT, state=tk.NORMAL)

    def _hover(self, widget: tk.Widget, hover: str, normal: str) -> None:
        widget.bind("<Enter>", lambda _: widget.config(bg=hover))
        widget.bind("<Leave>", lambda _: widget.config(bg=normal))
