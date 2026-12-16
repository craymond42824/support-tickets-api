from repository import TicketRepository
from models import Ticket, TicketCreate

class TicketNotFound(Exception):
    pass

class DuplicateTicket(Exception):
    pass

class TicketService:
    def __init__(self, repo: TicketRepository):
        self.repo = repo                       
    def create(self, data: TicketCreate) -> Ticket:
        with self.repo.lock:
            if self.repo.find_by_title(data.title) is not None:
                raise DuplicateTicket("A ticket with this title already exists")
            return self.repo.add(data)
    def get(self, ticket_id: int) -> Ticket:
        ticket = self.repo.get(ticket_id)
        if ticket is None:
            raise TicketNotFound("Ticket not found")
        return ticket
    def list(self) -> list[Ticket]:
        return self.repo.list_all()