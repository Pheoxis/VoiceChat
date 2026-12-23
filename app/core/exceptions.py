"""Application-specific exception hierarchy."""


class AppError(Exception):
    """Base exception for Voice_chat_YP application errors."""

    def __init__(self, message: str = "An application error occurred") -> None:
        self.message = message
        super().__init__(self.message)


class ConfigurationError(AppError):
    """Raised when configuration is invalid or incomplete."""


class ValidationError(AppError):
    """Raised when domain or request validation fails."""
