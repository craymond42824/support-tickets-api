from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal

class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120)     
    description: str | None = Field(max_length=1000)
    priority: Literal["low", "medium", "high", "urgent"]= "medium"
    customer_email: str = Field(pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")

class Ticket(TicketCreate):
    id: int = Field(gt=0)
    status: Literal["open", "closed"] = "open"
    created_at: datetime
    key: str | None = Field(default=None, description="Idempotency key used for ticket creation")