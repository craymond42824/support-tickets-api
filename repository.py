from itertools import count
from threading import Lock
from datetime import datetime, timezone
from models import Ticket, TicketCreate


class TicketRepository:
    def __init__(self):
        self._tickets: dict[int, Ticket] = {}     
        self._ids = count(1)                  
        self.lock = Lock()                    

    def add(self, data: TicketCreate) -> Ticket:
        ticket = Ticket(id=next(self._ids), status='open', created_at=datetime.now(timezone.utc),
        **data.model_dump())
        self._tickets[ticket.id] = ticket
        return ticket   
    
    def get(self, ticket_id: int) -> Ticket | None:
        return self._tickets.get(ticket_id)

    def find_by_id(self, ticket_id: int) -> Ticket | None:
        for ticket in self._tickets.values():
            if ticket.id == ticket_id:
                return ticket
        return None
    
    def find_by_title(self, title: str) -> Ticket | None:
        for ticket in self._tickets.values():
            if ticket.title.strip().lower() == title.strip().lower():
                return ticket
        return None

    def find_by_customer_email(self, customer_email: str) -> Ticket | None:
        for ticket in self._tickets.values():
            if ticket.customer_email.strip().lower() == customer_email.strip().lower():
                return ticket
        return None
    
    def list_all(self) -> list[Ticket]:
        return list(self._tickets.values())

    def save(self, ticket: Ticket) -> Ticket:
        self._tickets[ticket.id] = ticket
        return ticket

    def delete(self, ticket_id: int) -> None:
        del self._tickets[ticket_id]

    def replace(self, ticket_id: int, data: TicketCreate) -> Ticket:
        ticket = Ticket(id=ticket_id, status='open', created_at=datetime.now(timezone.utc),
        **data.model_dump())
        self._tickets[ticket.id] = ticket
        return ticket

    def get_key(self, key: str) -> tuple[TicketCreate, Ticket] | None:
        for ticket in self._tickets.values():
            if getattr(ticket, 'key', None) == key:
                return (TicketCreate(title=ticket.title, description=ticket.description, priority=ticket.priority, customer_email=ticket.customer_email), ticket)
        return None

    def save_key(self, key: str, data: TicketCreate, ticket: Ticket) -> None:
        setattr(ticket, 'key', key)
        self._tickets[ticket.id] = ticket