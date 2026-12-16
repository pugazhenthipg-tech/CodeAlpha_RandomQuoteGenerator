"""Health-check endpoint."""

from fastapi import APIRouter

from ..config import APP_TITLE, APP_VERSION
from ..schemas import HealthOut

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=HealthOut)
def health() -> dict[str, str]:
    return {"status": "ok", "app": APP_TITLE, "version": APP_VERSION}
