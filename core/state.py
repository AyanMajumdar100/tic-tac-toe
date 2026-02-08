from typing import Final
from collections import deque

from core.errors import InvalidMoveError


class GameState:
    BOARD_SIZE: Final[int] = 3
    PLAYERS: Final[tuple[str, str]] = ("X", "O")
    MEMORY_LIMIT: Final[int] = 3

    def __init__(self, mode: str = "basic") -> None:
        if mode not in ("basic", "tricky"):
            raise ValueError("Mode must be 'basic' or 'tricky'")

        self.mode = mode

        self._board: list[list[str | None]] = [
            [None] * self.BOARD_SIZE for _ in range(self.BOARD_SIZE)
        ]
        self._current_player_index = 0
        self._winner: str | None = None

        self._player_moves = {
            "X": deque(),
            "O": deque(),
        }

    @property
    def current_player(self) -> str:
        return self.PLAYERS[self._current_player_index]

    @property
    def winner(self) -> str | None:
        return self._winner

    def board_snapshot(self) -> tuple[tuple[str | None, ...], ...]:
        return tuple(tuple(row) for row in self._board)

    def make_move(self, row: int, col: int) -> None:
        if self._winner:
            raise InvalidMoveError("Game already finished.")

        if not (0 <= row < 3 and 0 <= col < 3):
            raise InvalidMoveError("Move out of bounds.")

        if self._board[row][col] is not None:
            raise InvalidMoveError("Cell already occupied.")

        player = self.current_player
        self._board[row][col] = player

        if self.mode == "tricky":
            self._player_moves[player].append((row, col))
            if len(self._player_moves[player]) > self.MEMORY_LIMIT:
                old_r, old_c = self._player_moves[player].popleft()
                self._board[old_r][old_c] = None

        self._update_winner(player)

        if not self._winner:
            self._current_player_index = 1 - self._current_player_index

    def _update_winner(self, player: str) -> None:
        b = self._board

        for i in range(3):
            if all(b[i][c] == player for c in range(3)):
                self._winner = player
                return
            if all(b[r][i] == player for r in range(3)):
                self._winner = player
                return

        if all(b[i][i] == player for i in range(3)):
            self._winner = player
            return

        if all(b[i][2 - i] == player for i in range(3)):
            self._winner = player

    def is_draw(self) -> bool:
        if self.mode == "tricky":
            return False
        return all(cell for row in self._board for cell in row) and not self._winner

    def reset(self) -> None:
        self.__init__(self.mode)
