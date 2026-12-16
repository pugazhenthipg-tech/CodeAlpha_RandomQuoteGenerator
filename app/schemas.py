"""Pydantic schemas for API responses."""

from typing import Literal

from pydantic import BaseModel, ConfigDict


class OutputModel(BaseModel):
    """Base model that accepts SQLite row-style mappings."""

    model_config = ConfigDict(from_attributes=True)


class QuoteOut(OutputModel):
    id: int
    text: str
    author: str


class HealthOut(OutputModel):
    status: Literal["ok"]
    app: str
    version: str
