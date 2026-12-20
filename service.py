from repository import TicketRepository
from models import Ticket, TicketCreate

class TicketNotFound(Exception):
    pass

class DuplicateTicket(Exception):
    pass

class ClosedTicket(Exception):
    pass

class DeleteOpenTicket(Exception):
    pass

class KeyReused(Exception):
    pass

class TicketService:
    def __init__(self, repo: TicketRepository):
        self.repo = repo                       
    def create(self, data: TicketCreate, key: str | None = None) -> Ticket:
        with self.repo.lock:
            if key is not None:
                saved = self.repo.get_key(key)
                if saved is not None:
                    first_data, first_ticket = saved
                    if first_data != data:
                        raise KeyReused("This key has already been used for a different body")
                    return first_ticket
            if self.repo.find_by_title(data.title) is not None:
                raise DuplicateTicket("A ticket with this title already exists")
            if type(data) is not TicketCreate:
                raise ValueError("Invalid data type. Expected TicketCreate.")
            ticket = self.repo.add(data)
            if key is not None:
                self.repo.save_key(key, data, ticket)
            return ticket
    def get(self, ticket_id: int) -> Ticket:
        ticket = self.repo.get(ticket_id)
        if ticket is None:
            raise TicketNotFound("Ticket not found")
        if type(ticket_id) is not int:
            raise ValueError("Invalid ticket ID type. Expected int.")
        return ticket
    def list(self) -> list[Ticket]:
        return self.repo.list_all()
    def replace(self, ticket_id: int, data: TicketCreate) -> Ticket:
        with self.repo.lock:
            existing_ticket = self.repo.find_by_id(ticket_id)
            if existing_ticket is None:
                raise TicketNotFound("Ticket not found")
            if self.repo.find_by_title(data.title).status == 'open' and existing_ticket.title == data.title:
                raise DuplicateTicket("A ticket with this title already exists")
            if self.repo.find_by_title(data.title).status == 'closed':
                raise ClosedTicket("Cannot replace a closed ticket")
            if type(ticket_id) is not int:
                raise ValueError("Invalid ticket ID type. Expected int.")
            return self.repo.replace(ticket_id, data)
    def close(self, ticket_id: int) -> Ticket:
        with self.repo.lock:
            ticket = self.repo.get(ticket_id)
            if ticket is None:
                raise TicketNotFound("Ticket not found")
            ticket.status = 'closed'
            return self.repo.save(ticket)
    def delete(self, ticket_id: int) -> None:
        with self.repo.lock:
            ticket = self.repo.get(ticket_id)
            if ticket is None:
                raise TicketNotFound("Ticket not found")
            if ticket.status == 'open':
                raise DeleteOpenTicket("Cannot delete an open ticket")
            self.repo.delete(ticket_id)