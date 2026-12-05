from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel, Field, field_validator

class EventIn(BaseModel):
    source: str = Field(min_length=1, max_length=80)
    event_type: str = Field(min_length=1, max_length=80)
    severity: int = Field(ge=0, le=5)
    asset: str = Field(min_length=1, max_length=120)
    principal: str = Field(min_length=1, max_length=120)
    timestamp: datetime
    attributes: dict[str, Any] = Field(default_factory=dict)

    @field_validator("timestamp")
    @classmethod
    def normalise_timestamp(cls, value: datetime) -> datetime:
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)

class EventOut(EventIn):
    id: int

class AlertOut(BaseModel):
    id: int
    asset: str
    principal: str
    score: int
    title: str
    explanation: str
    evidence_event_ids: list[int]
    created_at: datetime
