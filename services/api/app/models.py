from datetime import datetime, timezone
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class EventInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_type: str = Field(min_length=2, max_length=80)
    source_ip: str = Field(min_length=3, max_length=45)
    severity: Literal["low", "medium", "high", "critical"] = "low"
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    details: dict[str, Any] = Field(default_factory=dict)


class EventResponse(BaseModel):
    id: int
    event_type: str
    source_ip: str
    severity: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)


class AlertResponse(BaseModel):
    id: int
    title: str
    description: str
    source_ip: str
    risk_score: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
