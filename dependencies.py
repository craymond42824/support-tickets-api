from repository import TicketRepository
from service import TicketService
from fastapi import Depends
from typing import Annotated

store = TicketRepository() 
      
def get_repo() -> TicketRepository:
    return store
# still created once, for the whole app
def get_service(repo: Annotated[TicketRepository, Depends(get_repo)]) -> TicketService:
    return TicketService(repo)

ServiceDep = Annotated[TicketService, Depends(get_service)]