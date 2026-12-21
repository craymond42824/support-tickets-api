from fastapi import APIRouter, status, Header, Query
from typing import Annotated, Literal
from models import Ticket, TicketCreate
from repository import TicketRepository
from service import TicketService
from dependencies import store, ServiceDep

router = APIRouter(prefix="/tickets", tags=["tickets"])
                      

@router.post("", response_model=Ticket, status_code=status.HTTP_201_CREATED)
def create_ticket(data: TicketCreate, service: ServiceDep, idempotency_key: Annotated[str | None, Header()] = None):
    return service.create(data, idempotency_key)

@router.get("", response_model=list[Ticket])
def get_all_tickets(
    service: ServiceDep,
    ticket_status: Annotated[Literal["open", "closed"] | None, Query(alias="status"),] = None,
    ):
    return service.list(status=ticket_status)

@router.get("/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int, service: ServiceDep):
    return service.get(ticket_id)

@router.put("/{ticket_id}", response_model=Ticket)
def replace_ticket(ticket_id: int, data: TicketCreate, service: ServiceDep):
    return service.replace(ticket_id, data)

@router.post("/{ticket_id}/close", response_model=Ticket)
def close_ticket(ticket_id: int, service: ServiceDep):
    return service.close(ticket_id)

@router.delete("/{ticket_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_ticket(ticket_id: int, service: ServiceDep):
    service.delete(ticket_id)