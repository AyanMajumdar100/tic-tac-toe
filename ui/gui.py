import tkinter as tk
from tkinter import messagebox

from core.errors import InvalidMoveError
from core.state import GameState


class TicTacToeGUI:
    BG = "#020617"
    PANEL = "#0f172a"
    CELL = "#1e293b"
    CELL_HOVER = "#334155"
    TEXT = "#e5e7eb"
    X_COLOR = "#38bdf8"
    O_COLOR = "#f472b6"
    RESET = "#7c3aed"
    RESET_HOVER = "#6d28d9"
    MENU_BTN = "#1f2937"
    MENU_BTN_HOVER = "#374151"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.game = GameState()
        self.buttons: list[list[tk.Button]] = []
        self.mode = "basic"

        self.root.title("Tic Tac Toe")
        self.root.configure(bg=self.BG)

        self.status = tk.StringVar(value="")
        self._show_main_menu()

    def _show_main_menu(self) -> None:
        self._clear_window()

        container = tk.Frame(self.root, bg=self.BG, padx=80, pady=80)
        container.pack()

        title = tk.Label(
            container,
            text="TIC TAC TOE",
            font=("Segoe UI", 42, "bold"),
            fg=self.TEXT,
            bg=self.BG,
        )
        title.pack(pady=(0, 50))

        basic_btn = tk.Button(
            container,
            text="Play Basic",
            font=("Segoe UI", 18, "bold"),
            width=20,
            height=2,
            bg=self.RESET,
            fg="white",
            relief="flat",
            command=lambda: self._start_game("basic"),
        )
        basic_btn.pack(pady=15)
        self._hover(basic_btn, self.RESET_HOVER, self.RESET)

        tricky_btn = tk.Button(
            container,
            text="Play Tricky Tiles",
            font=("Segoe UI", 18, "bold"),
            width=20,
            height=2,
            bg=self.MENU_BTN,
            fg="white",
            relief="flat",
            command=lambda: self._start_game("tricky"),
        )
        tricky_btn.pack(pady=15)
        self._hover(tricky_btn, self.MENU_BTN_HOVER, self.MENU_BTN)

    def _start_game(self, mode: str) -> None:
        self.mode = mode
        self.game = GameState(mode=mode)
        self._clear_window()
        self._build_ui()

    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg=self.BG, padx=60, pady=20)
        container.pack()

        title = tk.Label(
            container,
            text=f"Mode: {self.mode.capitalize()}",
            font=("Segoe UI", 18, "bold"),
            fg=self.TEXT,
            bg=self.BG,
        )
        title.pack(pady=(0, 15))

        board = tk.Frame(container, bg=self.PANEL, padx=12, pady=12)
        board.pack()

        self.buttons.clear()

        for r in range(3):
            row: list[tk.Button] = []
            for c in range(3):
                btn = tk.Button(
                    board,
                    text="",
                    width=5,
                    height=2,
                    font=("Segoe UI", 26, "bold"),
                    bg=self.CELL,
                    fg=self.TEXT,
                    relief="flat",
                    activebackground=self.CELL_HOVER,
                    command=lambda r=r, c=c: self._handle_click(r, c),
                )
                btn.grid(row=r, column=c, padx=7, pady=7)
                self._hover(btn, self.CELL_HOVER, self.CELL)
                row.append(btn)
            self.buttons.append(row)

        status_lbl = tk.Label(
            container,
            textvariable=self.status,
            font=("Segoe UI", 12),
            fg=self.TEXT,
            bg=self.BG,
            pady=8,
        )
        status_lbl.pack()

        self.status.set(f"Player {self.game.current_player}'s turn")

        reset_btn = tk.Button(
            container,
            text="RESET GAME",
            font=("Segoe UI", 14, "bold"),
            bg=self.RESET,
            fg="white",
            relief="flat",
            padx=25,
            pady=8,
            command=self._reset,
        )
        reset_btn.pack(pady=8)
        self._hover(reset_btn, self.RESET_HOVER, self.RESET)

        back_btn = tk.Button(
            container,
            text="Back to Main Menu",
            font=("Segoe UI", 12),
            bg=self.MENU_BTN,
            fg="white",
            relief="flat",
            padx=20,
            pady=6,
            command=self._show_main_menu,
        )
        back_btn.pack(pady=(5, 0))
        self._hover(back_btn, self.MENU_BTN_HOVER, self.MENU_BTN)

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

    def _render(self) -> None:
        board = self.game.board_snapshot()
        for r in range(3):
            for c in range(3):
                value = board[r][c]
    
                if value == "X":
                    self.buttons[r][c].config(text="X", fg=self.X_COLOR)
                elif value == "O":
                    self.buttons[r][c].config(text="O", fg=self.O_COLOR)
                else:
                    self.buttons[r][c].config(text="", fg=self.TEXT)


    def _disable_board(self) -> None:
        for row in self.buttons:
            for btn in row:
                btn.config(state=tk.DISABLED)

    def _reset(self) -> None:
        self.game.reset()
        self.status.set(f"Player {self.game.current_player}'s turn")
        for row in self.buttons:
            for btn in row:
                btn.config(text="", fg=self.TEXT, state=tk.NORMAL)

    def _clear_window(self) -> None:
        for widget in self.root.winfo_children():
            widget.destroy()

    def _hover(self, widget: tk.Widget, hover: str, normal: str) -> None:
        widget.bind("<Enter>", lambda _: widget.config(bg=hover))
        widget.bind("<Leave>", lambda _: widget.config(bg=normal))
