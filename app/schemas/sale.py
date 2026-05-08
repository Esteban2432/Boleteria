from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class SaleCreate(BaseModel):
    event_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


class SaleRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    event_id: int
    quantity: int
    status: str
    created_at: datetime
