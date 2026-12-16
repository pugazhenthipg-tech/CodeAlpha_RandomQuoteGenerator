"""Application configuration for the Random Quote Generator.

This module contains only path and naming configuration. No application
features are implemented here.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
STATIC_DIR = BASE_DIR / "static"
DATABASE_PATH = DATA_DIR / "quotes.db"

APP_TITLE = "Random Quote Generator"
APP_VERSION = "1.0.0"
API_PREFIX = "/api"


def ensure_data_directory() -> None:
    """Create the project data directory if it does not already exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
