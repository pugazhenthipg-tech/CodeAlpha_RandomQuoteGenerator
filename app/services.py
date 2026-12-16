"""Application services: validation, business rules, and transaction boundaries."""

from typing import Any

from . import repositories as repo
from .database import db_connection
from .errors import NotFoundError, ValidationProblem


def list_quotes() -> list[dict[str, Any]]:
    with db_connection() as connection:
        return repo.list_quotes(connection)


def get_quote(quote_id: int) -> dict[str, Any]:
    with db_connection() as connection:
        quote = repo.get_quote(connection, quote_id)
    if quote is None:
        raise NotFoundError(f"Quote {quote_id} was not found.")
    return quote


def get_random_quote(exclude_id: int | None = None) -> dict[str, Any]:
    with db_connection() as connection:
        quote = repo.get_random_quote(connection, exclude_id)

        if quote is None and exclude_id is not None:
            # With only one quote in storage, repeats are unavoidable.
            quote = repo.get_random_quote(connection)

        if quote is None:
            raise ValidationProblem("No quotes are available.")

        return quote
