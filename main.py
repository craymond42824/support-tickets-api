from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from routes import router
from service import TicketNotFound, DuplicateTicket, WrongDataType, ClosedTicket, DeleteOpenTicket, KeyReused


app = FastAPI(title="Support Tickets API")
app.include_router(router)                     

ERROR_CODES = {TicketNotFound: 404, DuplicateTicket: 409, WrongDataType: 422, ClosedTicket: 409, DeleteOpenTicket: 409, KeyReused: 422}

def handle_service_error(request: Request, error: Exception):
    return JSONResponse(status_code=ERROR_CODES[type(error)],
            content={"detail": str(error)})
for error_type in ERROR_CODES:
    app.add_exception_handler(error_type, handle_service_error)