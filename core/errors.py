class InvalidMoveError(Exception):
    """Raised when a move violates game rules."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class GameOverError(Exception):
    """Raised when an action is attempted after the game has concluded."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class InvalidGameStateError(Exception):
    """Raised when the game state is found to be invalid or corrupted."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class UIInitializationError(Exception):
    """Raised when the UI layer fails to initialize properly."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class NetworkError(Exception):
    """Raised when a network-related error occurs in multiplayer mode."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class PlayerNotFoundError(Exception):
    """Raised when a specified player cannot be found."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class InvalidConfigurationError(Exception):
    """Raised when the game configuration is invalid."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class SaveLoadError(Exception):
    """Raised when there is an error saving or loading the game state."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class TimeoutError(Exception):
    """Raised when a network operation times out."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message
