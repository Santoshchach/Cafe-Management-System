import reflex as rx
from typing import Optional
import logging
from app.models import Table


class TableState(rx.State):
    tables: list[Table] = [
        {
            "id": 1,
            "name": "Table 1",
            "type": "Couple",
            "capacity": 2,
            "status": "Vacant",
            "session_start": None,
        },
        {
            "id": 2,
            "name": "Table 2",
            "type": "Family",
            "capacity": 4,
            "status": "Occupied",
            "session_start": None,
        },
    ]
    show_add_dialog: bool = False
    new_table_name: str = ""
    new_table_type: str = "Couple"
    new_table_capacity: int = 2
    selected_table: Optional[Table] = None
    show_qr_dialog: bool = False
    table_types: list[str] = ["Single", "Couple", "Family", "Large Group"]
    _next_id: int = 3

    @rx.event
    def load_tables(self):
        """Load tables (Mock implementation)."""
        pass

    @rx.event
    def add_table(self):
        """Add a new table."""
        new_table: Table = {
            "id": self._next_id,
            "name": self.new_table_name,
            "type": self.new_table_type,
            "capacity": self.new_table_capacity,
            "status": "Vacant",
            "session_start": None,
        }
        self._next_id += 1
        self.tables.append(new_table)
        self.show_add_dialog = False
        self.reset_form()

    @rx.event
    def delete_table(self, table_id: int):
        """Delete a table."""
        self.tables = [t for t in self.tables if t["id"] != table_id]

    @rx.event
    def toggle_status(self, table_id: int):
        """Toggle table status between Vacant and Occupied."""
        new_tables = []
        for t in self.tables:
            if t["id"] == table_id:
                if t["status"] == "Vacant":
                    t["status"] = "Occupied"
                    from datetime import datetime

                    t["session_start"] = datetime.now().isoformat()
                else:
                    t["status"] = "Vacant"
                    t["session_start"] = None
            new_tables.append(t)
        self.tables = new_tables

    @rx.event
    def start_session(self, table_id: int):
        """Start a session for a table (Called by OrderState)."""
        for t in self.tables:
            if t["id"] == table_id:
                if t["status"] == "Vacant":
                    t["status"] = "Occupied"
                    from datetime import datetime

                    t["session_start"] = datetime.now().isoformat()

    @rx.event
    def reset_form(self):
        self.new_table_name = ""
        self.new_table_type = "Couple"
        self.new_table_capacity = 2

    @rx.event
    def open_qr_code(self, table: Table):
        self.selected_table = table
        self.show_qr_dialog = True

    @rx.event
    def close_qr_code(self):
        self.show_qr_dialog = False
        self.selected_table = None

    @rx.event
    def toggle_add_dialog(self):
        self.show_add_dialog = not self.show_add_dialog

    @rx.event
    def set_new_table_type(self, value: str):
        self.new_table_type = value

    @rx.event
    def set_new_table_name(self, value: str):
        self.new_table_name = value

    @rx.event
    def set_new_table_capacity(self, value: str):
        try:
            self.new_table_capacity = int(value)
        except ValueError as e:
            logging.exception(f"Error parsing capacity: {e}")
            self.new_table_capacity = 0

    @rx.var
    def selected_table_name(self) -> str:
        return self.selected_table["name"] if self.selected_table else ""

    @rx.var
    def qr_code_data(self) -> str:
        if not self.selected_table:
            return ""
        base_url = "http://localhost:3000"
        return f"{base_url}/table/{self.selected_table['id']}"

    show_checkout_dialog: bool = False
    bill_details: dict = {
        "items_total": 0.0,
        "time_charge": 0.0,
        "total": 0.0,
        "duration_minutes": 0,
    }
    table_order_items: list[dict] = []

    @rx.event
    async def open_checkout(self, table: Table):
        self.selected_table = table
        await self.calculate_bill(table["id"])
        self.show_checkout_dialog = True

    @rx.event
    def close_checkout(self):
        self.show_checkout_dialog = False
        self.selected_table = None

    @rx.event
    async def calculate_bill(self, table_id: int):
        from app.states.order_state import OrderState
        from app.states.menu_state import MenuState
        from datetime import datetime

        order_state = await self.get_state(OrderState)
        menu_state = await self.get_state(MenuState)
        raw_items = order_state.get_order_items_for_table(table_id)
        items_total = 0.0
        enriched_items = []
        menu_map = {m["id"]: m for m in menu_state.items}
        for item in raw_items:
            m_item = menu_map.get(item["menu_item_id"])
            if m_item:
                line_total = item["quantity"] * item["price_at_time"]
                items_total += line_total
                enriched_items.append(
                    {
                        "name": m_item["name"],
                        "quantity": item["quantity"],
                        "price": item["price_at_time"],
                        "total": line_total,
                    }
                )
        self.table_order_items = enriched_items
        time_charge = 0.0
        duration_minutes = 0
        current_table = next((t for t in self.tables if t["id"] == table_id), None)
        if current_table and current_table["session_start"]:
            try:
                start_time = datetime.fromisoformat(current_table["session_start"])
                duration = datetime.now() - start_time
                duration_minutes = int(duration.total_seconds() / 60)
                time_charge = duration_minutes / 60 * 500
            except Exception as e:
                logging.exception(f"Error calculating time charge: {e}")
        self.bill_details = {
            "items_total": round(items_total, 2),
            "time_charge": round(time_charge, 2),
            "total": round(items_total + time_charge, 2),
            "duration_minutes": duration_minutes,
        }

    @rx.event
    async def process_payment(self):
        from app.states.order_state import OrderState
        from app.states.analytics_state import AnalyticsState

        if not self.selected_table:
            return
        table_id = self.selected_table["id"]
        analytics_state = await self.get_state(AnalyticsState)
        total_items_count = sum((item["quantity"] for item in self.table_order_items))
        analytics_state.record_transaction(
            self.bill_details["total"], total_items_count
        )
        order_state = await self.get_state(OrderState)
        order_state.complete_orders_for_table(table_id)
        self.toggle_status(table_id)
        self.show_checkout_dialog = False
        self.selected_table = None
        return rx.toast.success("Payment processed successfully")