Support Tickets API - This project uses FastAPI to allow users to create, read, update, and delete support tickets

Install: pip install "fastapi[standard]"
         pip install pytest httpx

Run: pytest

Endpoints: POST /tickets
           GET /tickets
           GET /tickets/{ticket_id}
           PUT /tickets/{ticket_id}
           POST /tickets/{ticket_id}/close
           DELETE /tickets/{ticket_id}
