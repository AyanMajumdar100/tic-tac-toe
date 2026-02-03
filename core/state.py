from typing import Final

from core.errors import InvalidMoveError


class GameState:
    BOARD_SIZE: Final[int] = 3
    MAX_MOVES: Final[int] = 9
    PLAYERS: Final[tuple[str, str]] = ("X", "O")

    def __init__(self) -> None:
        self._board: list[list[str | None]] = [
            [None] * self.BOARD_SIZE for _ in range(self.BOARD_SIZE)
        ]
        self._current_player_index = 0
        self._winner: str | None = None
        self._moves_played = 0

        self._row_count = {p: [0] * 3 for p in self.PLAYERS}
        self._col_count = {p: [0] * 3 for p in self.PLAYERS}
        self._diag_count = {p: [0, 0] for p in self.PLAYERS}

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
        self._moves_played += 1

        self._row_count[player][row] += 1
        self._col_count[player][col] += 1

        if row == col:
            self._diag_count[player][0] += 1
        if row + col == 2:
            self._diag_count[player][1] += 1

        if (
            self._row_count[player][row] == 3
            or self._col_count[player][col] == 3
            or self._diag_count[player][0] == 3
            or self._diag_count[player][1] == 3
        ):
            self._winner = player
        else:
            self._current_player_index = 1 - self._current_player_index

    def is_draw(self) -> bool:
        return self._moves_played == self.MAX_MOVES and self._winner is None

    def reset(self) -> None:
        self.__init__() # Re-initialize the game state
