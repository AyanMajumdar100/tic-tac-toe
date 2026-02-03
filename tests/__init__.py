from core.state import GameState


def create_game(moves: list[tuple[int, int]]) -> GameState:
    game = GameState()
    for r, c in moves:
        game.make_move(r, c)
    return game


__all__ = ["create_game"]

