from fastapi.testclient import TestClient

from app.main import app, orders

client = TestClient(app)

def setup_function():
    orders.clear()

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "UP"

def test_create_and_retrieve_order():
    payload = {
        "customer_name": "Asha Sen",
        "product": "Wireless Mouse",
        "quantity": 2,
        "unit_price": 799.50,
    }
    created = client.post("/orders", json=payload)
    assert created.status_code == 201
    order_id = created.json()["id"]
    fetched = client.get(f"/orders/{order_id}")
    assert fetched.status_code == 200
    assert fetched.json()["total"] == 1599.0

def test_reject_invalid_quantity():
    payload = {
        "customer_name": "Asha Sen",
        "product": "Wireless Mouse",
        "quantity": 0,
        "unit_price": 799.50,
    }
    assert client.post("/orders", json=payload).status_code == 422

def test_update_status():
    payload = {
        "customer_name": "Ravi Das",
        "product": "Keyboard",
        "quantity": 1,
        "unit_price": 1200,
    }
    order_id = client.post("/orders", json=payload).json()["id"]
    response = client.patch(
        f"/orders/{order_id}/status",
        json={"status": "PROCESSING"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "PROCESSING"
