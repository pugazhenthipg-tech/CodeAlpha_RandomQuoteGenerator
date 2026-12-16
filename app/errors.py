"""Domain errors shared by services and FastAPI exception handlers."""


class AppError(Exception):
    """Base class for expected application errors."""

    status_code = 500

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class NotFoundError(AppError):
    """Raised when a requested resource does not exist."""

    status_code = 404


class ValidationProblem(AppError):
    """Raised for business-rule validation failures."""

    status_code = 400
