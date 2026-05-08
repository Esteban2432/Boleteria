from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class EventBase(BaseModel):
    name: str = Field(min_length=3, max_length=150)
    description: str | None = None
    event_date: date
    total_seats: int = Field(gt=0)


class EventCreate(EventBase):
    pass


class EventRead(EventBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sold_seats: int
    created_at: datetime
    updated_at: datetime
    remaining_seats: int
