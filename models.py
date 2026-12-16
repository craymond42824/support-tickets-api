from pydantic import BaseModel, Field, Literal
from datetime import datetime

class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120)     
    description: str | None = Field(max_length=1000)
    priority: str = Field(default="medium", literal=["low", "medium", "high", "urgent"])
    customer_email: str = Field(pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")

class Ticket(TicketCreate):
    id: int = Field(gt=0)
    status: str = Field(default="open", literal=["open", "closed"])
    created_at: datetime