from enum import Enum
from typing import Optional
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(
    title="Order Management API",
    description="A small training application for an Agentic DevSecOps delivery lifecycle.",
    version="1.0.0",
)

class OrderStatus(str, Enum):
    CREATED = "CREATED"
    PROCESSING = "PROCESSING"
    SHIPPED = "SHIPPED"
    CANCELLED = "CANCELLED"

class OrderCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=80)
    product: str = Field(min_length=2, max_length=100)
    quantity: int = Field(gt=0, le=1000)
    unit_price: float = Field(gt=0, le=100000)

class OrderStatusUpdate(BaseModel):
    status: OrderStatus

orders: dict[str, dict] = {}

@app.get("/")
def root():
    return {"application": "Order Management API", "version": app.version, "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "UP", "service": "order-management"}

@app.get("/ready")
def readiness():
    return {"status": "READY", "checks": {"application": "OK", "storage": "in-memory"}}

@app.post("/orders", status_code=201)
def create_order(payload: OrderCreate):
    order_id = str(uuid4())
    order = {
        "id": order_id,
        **payload.model_dump(),
        "total": round(payload.quantity * payload.unit_price, 2),
        "status": OrderStatus.CREATED,
    }
    orders[order_id] = order
    return order

@app.get("/orders")
def list_orders(status: Optional[OrderStatus] = None):
    result = list(orders.values())
    if status:
        result = [order for order in result if order["status"] == status]
    return {"count": len(result), "items": result}

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders[order_id]

@app.patch("/orders/{order_id}/status")
def update_order_status(order_id: str, payload: OrderStatusUpdate):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    orders[order_id]["status"] = payload.status
    return orders[order_id]
