from fastapi import APIRouter, status
from models import Ticket, TicketCreate
from repository import TicketRepository
from service import TicketService
import service

router = APIRouter(prefix="/tickets", tags=["tickets"])
store = TicketRepository()                       

@router.post("", response_model=Ticket, status_code=status.HTTP_201_CREATED)
def create_ticket(data: TicketCreate):
    service = TicketService(store)               
    return service.create(data)

@router.get("", response_model=list[Ticket])
def get_all_tickets():
    service = TicketService(store)               
    return service.list()

@router.get("/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int):
    service = TicketService(store)
    return service.get(ticket_id)