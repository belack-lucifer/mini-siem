from datetime import datetime, timezone
from pydantic import BaseModel, Field

class Event(BaseModel):
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    source: str
    event_type: str
    src_ip: str | None = None
    username: str | None = None
    message: str | None = None
    metadata: dict = Field(default_factory=dict)

class Alert(BaseModel):
    id: int
    rule_id: str
    severity: str
    title: str
    timestamp: datetime
    source_ip: str | None = None
    username: str | None = None
    event_type: str
