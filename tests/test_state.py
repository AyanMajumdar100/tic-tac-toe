import pytest

from core.state import GameState
from core.errors import InvalidMoveError


def test_turn_switch() -> None:
    game = GameState()
    game.make_move(0, 0)
    assert game.current_player == "O"


def test_invalid_move_out_of_bounds() -> None:
    game = GameState()
    with pytest.raises(InvalidMoveError):
        game.make_move(5, 5)


def test_invalid_move_occupied() -> None:
    game = GameState()
    game.make_move(0, 0)
    with pytest.raises(InvalidMoveError):
        game.make_move(0, 0)


def test_win_row() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(1, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)
    assert game.winner == "X"


def test_win_column() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(0, 1)
    game.make_move(1, 0)
    game.make_move(1, 1)
    game.make_move(2, 0)
    assert game.winner == "X"


def test_win_diagonal() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)
    game.make_move(2, 2)
    assert game.winner == "X"


def test_game_in_progress() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(1, 1)
    assert game.winner is None
    assert not game.is_draw()


def test_reset_game() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(1, 1)
    game.reset()

    empty_board = [
        [None, None, None],
        [None, None, None],
        [None, None, None],
    ]

    assert game.board_snapshot() == tuple(tuple(r) for r in empty_board)
    assert game.current_player == "X"
    assert game.winner is None


# NEW TESTS FOR VERSION 2.0


def test_only_four_moves_kept_per_player() -> None:
    game = GameState()

    # X plays 5 moves
    game.make_move(0, 0)
    game.make_move(1, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)
    game.make_move(1, 2)
    game.make_move(2, 0)
    game.make_move(2, 1)
    game.make_move(2, 2)  # 5th X move → oldest X removed

    board = game.board_snapshot()

    # First X move (0,0) should be gone
    assert board[0][0] is None


def test_oldest_move_removed_correctly() -> None:
    game = GameState()

    moves = [
        (0, 0), (1, 0),
        (0, 1), (1, 1),
        (0, 2), (1, 2),
        (2, 0), (2, 1),
        (2, 2),
    ]

    for r, c in moves:
        game.make_move(r, c)

    board = game.board_snapshot()

    assert board[0][0] is None  # first X removed
    assert board[2][2] == "X"   # newest X exists


def test_winner_still_detected_with_rolling_moves() -> None:
    game = GameState()

    game.make_move(0, 0)
    game.make_move(1, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)

    assert game.winner == "X"


def test_board_never_exceeds_four_marks_per_player() -> None:
    game = GameState()

    for i in range(5):
        game.make_move(i % 3, 0)
        game.make_move(i % 3, 1)

    board = game.board_snapshot()

    x_count = sum(cell == "X" for row in board for cell in row)
    o_count = sum(cell == "O" for row in board for cell in row)

    assert x_count <= 4
    assert o_count <= 4


def test_no_winner_initial() -> None:
    game = GameState()
    assert game.winner is None
