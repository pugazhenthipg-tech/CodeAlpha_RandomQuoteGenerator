"""Quote endpoints."""

from fastapi import APIRouter, Query

from .. import services
from ..schemas import QuoteOut

router = APIRouter(prefix="/quotes", tags=["quotes"])


@router.get("", response_model=list[QuoteOut])
def list_quotes() -> list[dict]:
    return services.list_quotes()


@router.get("/random", response_model=QuoteOut)
def get_random_quote(exclude_id: int | None = Query(default=None, gt=0)) -> dict:
    return services.get_random_quote(exclude_id)


@router.get("/{quote_id}", response_model=QuoteOut)
def get_quote(quote_id: int) -> dict:
    return services.get_quote(quote_id)
