import pytest

from core.state import GameState
from core.errors import InvalidMoveError


def test_turn_switch() -> None:
    game = GameState()
    game.make_move(0, 0)
    assert game.current_player == "O"


def test_invalid_move() -> None:
    game = GameState()
    with pytest.raises(InvalidMoveError):
        game.make_move(5, 5)


def test_win_row() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(1, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)
    assert game.winner == "X"


def test_draw() -> None:
    game = GameState()
    moves = [
        (0, 0), (0, 1), (0, 2),
        (1, 1), (1, 0), (1, 2),
        (2, 1), (2, 0), (2, 2),
    ]
    for r, c in moves:
        game.make_move(r, c)

    assert game.is_draw()
    assert game.winner is None

def test_game_in_progress() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(1, 1)
    assert not game.is_draw()
    assert game.winner is None

def test_win_diagonal() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)
    game.make_move(2, 2)
    assert game.winner == "X"

def test_win_column() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(0, 1)
    game.make_move(1, 0)
    game.make_move(1, 1)
    game.make_move(2, 0)
    assert game.winner == "X"

def test_invalid_move_occupied() -> None:
    game = GameState()
    game.make_move(0, 0)
    with pytest.raises(InvalidMoveError):
        game.make_move(0, 0)

def test_full_game_play() -> None:  
    game = GameState()
    moves = [
        (0, 0), (1, 1), (0, 1),
        (1, 0), (0, 2)
    ]
    for r, c in moves:
        game.make_move(r, c)

    assert game.winner == "X"

def test_no_winner_initial() -> None:
    game = GameState()
    assert game.winner is None

def test_no_winner_partial_game() -> None:
    game = GameState()
    game.make_move(0, 0)
    game.make_move(1, 1)
    assert game.winner is None

def test_board_state() -> None:
    game = GameState()
    moves = [
        (0, 0), (1, 1), (0, 1),
        (1, 0), (0, 2)
    ]
    for r, c in moves:
        game.make_move(r, c)

    expected_board = [
        ["X", "X", "X"],
        ["O", "O", None],
        [None, None, None],
    ]
    assert game.board == expected_board

def test_reset_game() -> None:
    game = GameState()
    moves = [
        (0, 0), (1, 1), (0, 1),
        (1, 0), (0, 2)
    ]
    for r, c in moves:
        game.make_move(r, c)

    game.reset()
    expected_board = [
        [None, None, None],
        [None, None, None],
        [None, None, None],
    ]
    assert game.board == expected_board
    assert game.current_player == "X"
    assert game.winner is None

def test_alternate_starting_player() -> None:
    game = GameState(starting_player="O")
    assert game.current_player == "O"
    game.make_move(0, 0)
    assert game.current_player == "X"

def test_invalid_starting_player() -> None:
    with pytest.raises(ValueError):
        GameState(starting_player="Z")

