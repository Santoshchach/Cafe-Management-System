import reflex as rx
from typing import TypedDict
from datetime import datetime


class User(TypedDict):
    """Admin user model."""

    username: str
    password: str
    created_at: datetime


class Table(TypedDict):
    """Restaurant table model."""

    id: int
    name: str
    type: str
    capacity: int
    status: str
    session_start: str | None


class MenuItem(TypedDict):
    """Menu Item model (Placeholder for Phase 2)."""

    id: int
    name: str
    description: str
    price: float
    category: str
    image_url: str
    is_available: bool


class Order(TypedDict):
    """Order model (Placeholder for Phase 2)."""

    id: int
    table_id: int
    status: str
    created_at: datetime
    total_amount: float


class OrderItem(TypedDict):
    """Order Item model (Placeholder for Phase 2)."""

    id: int
    order_id: int
    menu_item_id: int
    quantity: int
    price_at_time: float