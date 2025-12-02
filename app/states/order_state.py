import reflex as rx
from typing import Optional
from datetime import datetime
import logging
from app.models import Order, OrderItem
from app.states.menu_state import MenuState
from app.states.table_state import TableState


class OrderState(rx.State):
    current_table_id: int = 0
    cart: dict[str, int] = {}
    orders: list[Order] = []
    order_items: list[OrderItem] = []
    _next_order_id: int = 1
    is_order_placed: bool = False

    @rx.event
    def set_table_id(self):
        """Get table ID from URL parameters."""
        try:
            tid = self.router.page.params.get("table_id", "0")
            if isinstance(tid, list):
                tid = tid[0] if tid else "0"
            self.current_table_id = int(tid)
            logging.info(f"Table ID set to: {self.current_table_id}")
        except (ValueError, TypeError) as e:
            logging.exception(f"Error parsing table_id: {e}")
            self.current_table_id = 0

    @rx.var
    def cart_count(self) -> int:
        return sum(self.cart.values())

    @rx.var
    def cart_total(self) -> float:
        total = 0.0
        return 0.0

    @rx.event
    def add_to_cart(self, item_id: int):
        sid = str(item_id)
        current_qty = self.cart.get(sid, 0)
        self.cart[sid] = current_qty + 1

    @rx.event
    def remove_from_cart(self, item_id: int):
        sid = str(item_id)
        current_qty = self.cart.get(sid, 0)
        if current_qty > 1:
            self.cart[sid] = current_qty - 1
        elif current_qty == 1:
            del self.cart[sid]

    @rx.event
    def clear_cart(self):
        self.cart = {}

    @rx.event
    async def place_order(self):
        if not self.cart:
            return
        menu_state = await self.get_state(MenuState)
        table_state = await self.get_state(TableState)
        total_amount = 0.0
        current_items = []
        for item in menu_state.items:
            sid = str(item["id"])
            if sid in self.cart:
                qty = self.cart[sid]
                price = item["price"]
                total_amount += price * qty
                current_items.append((item["id"], qty, price))
        order: Order = {
            "id": self._next_order_id,
            "table_id": self.current_table_id,
            "status": "Pending",
            "created_at": datetime.now(),
            "total_amount": total_amount,
        }
        self.orders.append(order)
        for iid, qty, price in current_items:
            self.order_items.append(
                {
                    "id": len(self.order_items) + 1,
                    "order_id": self._next_order_id,
                    "menu_item_id": iid,
                    "quantity": qty,
                    "price_at_time": price,
                }
            )
        self._next_order_id += 1
        table_state.start_session(self.current_table_id)
        self.cart = {}
        self.is_order_placed = True

    @rx.event
    def close_success_message(self):
        self.is_order_placed = False

    @rx.var
    def active_orders_count(self) -> int:
        return len([o for o in self.orders if o["status"] != "Completed"])

    @rx.event
    def get_orders_for_table(self, table_id: int) -> list[Order]:
        return [
            o
            for o in self.orders
            if o["table_id"] == table_id and o["status"] != "Completed"
        ]

    @rx.event
    def get_order_items_for_table(self, table_id: int) -> list[dict]:
        """Get detailed items for a table's active orders."""
        table_orders = self.get_orders_for_table(table_id)
        order_ids = [o["id"] for o in table_orders]
        items = []
        return [oi for oi in self.order_items if oi["order_id"] in order_ids]

    @rx.event
    def complete_orders_for_table(self, table_id: int):
        """Mark all active orders for a table as completed."""
        new_orders = []
        for o in self.orders:
            if o["table_id"] == table_id and o["status"] != "Completed":
                o["status"] = "Completed"
            new_orders.append(o)
        self.orders = new_orders