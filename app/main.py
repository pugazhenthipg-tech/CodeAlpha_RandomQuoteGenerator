"""FastAPI application entry point."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from .config import API_PREFIX, APP_TITLE, APP_VERSION, STATIC_DIR, ensure_data_directory
from .database import initialize_database
from .errors import AppError
from .routers import health, quotes


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Prepare storage before the app starts serving requests."""
    ensure_data_directory()
    initialize_database()
    yield


app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
    description="Fetch inspiring quotes from a seeded SQLite collection.",
    lifespan=lifespan,
)

app.include_router(health.router, prefix=API_PREFIX)
app.include_router(quotes.router, prefix=API_PREFIX)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.exception_handler(AppError)
async def handle_app_error(request: Request, error: AppError) -> JSONResponse:
    """Return domain errors as consistent JSON responses."""
    return JSONResponse(status_code=error.status_code, content={"detail": error.message})


@app.get("/", include_in_schema=False)
def serve_index() -> FileResponse:
    """Serve the single-page static frontend."""
    return FileResponse(STATIC_DIR / "index.html")
