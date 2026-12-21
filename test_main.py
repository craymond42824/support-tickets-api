from fastapi.testclient import TestClient
from main import app
from routes import router

app.include_router(router)
client = TestClient(app)

def test_create_ticket():
    response = client.post("/tickets", json={
        "title": "Cannot log in",
        "description": "This is a test ticket.",
        "priority": "high",
        "customer_email": "sara@example.com"
    }, headers={"idempotency-key": "unique-key-123"})
    assert response.status_code == 201
    assert response.json()["title"] == "Cannot log in"
    assert response.json()["id"] == 1
    assert response.json()["status"] == "open"

def test_post_duplicate_ticket():
    response = client.post("/tickets", json={
        "title": "Cannot log in",
        "description": "This is a test ticket.",
        "priority": "high",
        "customer_email": "sara@example.com"})
    assert response.status_code == 409

def test_capitalization_of_title_and_email():
    response = client.post("/tickets", json={
        "title": "CANNOT LOG IN",
        "description": "This is a test ticket.",
        "priority": "high",
        "customer_email": "Sara@example.com"}, headers={"idempotency-key": "unique-key-456"})
    assert response.status_code == 409

def test_validate_format():
    response = client.post("/tickets", json={
        "title": "Invalid Field Test",
        "description": "Testing invalid format.",
        "priority": "critical",
        "customer_email": "sara"}, headers={"idempotency-key": "unique-key-789"})
    assert response.status_code == 422

def test_get_missing_ticket():
    response = client.get("/tickets/99", headers={"idempotency-key": "unique-key-101"})
    assert response.status_code == 404

def test_get_invalid_ticket_id():
    response = client.get("/tickets/abc", headers={"idempotency-key": "unique-key-102"})
    assert response.status_code == 422

def test_delete_open_ticket():
    response = client.delete("/tickets/1", headers={"idempotency-key": "unique-key-103"})
    assert response.status_code == 409

def test_close_ticket():
    response = client.post("/tickets/1/close", headers={"idempotency-key": "unique-key-104"})
    assert response.status_code == 200
    assert response.json()["status"] == "closed"

def test_close_already_closed_ticket():
    response = client.post("/tickets/1/close", headers={"idempotency-key": "unique-key-105"})
    assert response.status_code == 200
    assert response.json()["status"] == "closed"

def test_replace_closed_ticket():
    response = client.put("/tickets/1", json={
        "title": "Can't log in",
        "description": "Trying to replace a closed ticket.",
        "priority": "high",
        "customer_email": "sara@example.com"}, headers={"idempotency-key": "unique-key-106"})
    assert response.status_code == 409

def test_create_ticket_with_reused_body():
    response = client.post("/tickets", json={
        "title": "Cannot log in",
        "description": "This is a test ticket.",
        "priority": "high",
        "customer_email": "sara@example.com"}, headers={"idempotency-key": "unique-key-107"})
    assert response.status_code == 201
    assert response.json()["id"] == 2

def test_get_closed_ticket():
    response = client.get("/tickets?status=closed", headers={"idempotency-key": "unique-key-108"})
    assert response.status_code == 200

def test_get_invalid_status():
    response = client.get("/tickets?status=done", headers={"idempotency-key": "unique-key-109"})
    assert response.status_code == 422

def test_abc_key():
    response = client.post("/tickets", json={
        "title": "test 1",
        "description": "This is a test ticket.",
        "priority": "high",
        "customer_email": "sara@example.com"}, headers={"idempotency-key": "abc"})
    assert response.status_code == 201
    assert response.json()["id"] == 3

def test_abc_key2():
    response = client.post("/tickets", json={
        "title": "test 1",
        "description": "This is a test ticket.",
        "priority": "high",
        "customer_email": "sara@example.com"}, headers={"idempotency-key": "abc"})
    assert response.status_code == 201
    assert response.json()["id"] == 3

def test_abc_key3():
    response = client.post("/tickets", json={
        "title": "test 3",
        "description": "This is a test ticket.",
        "priority": "high",
        "customer_email": "sara@example.com"}, headers={"idempotency-key": "abc"})
    assert response.status_code == 422

def test_delete_closed():
    response = client.delete("/tickets/1", headers={"idempotency-key": "unique-key-110"})
    assert response.status_code == 204

def test_get_deleted():
    response = client.get("/tickets/1", headers={"idempotency-key": "unique-key-111"})
    assert response.status_code == 404

    
