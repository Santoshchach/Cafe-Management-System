import reflex as rx
from datetime import datetime


class AnalyticsState(rx.State):
    total_revenue: float = 0.0
    total_sessions: int = 0
    items_sold: int = 0

    @rx.event
    def record_transaction(self, amount: float, items_count: int):
        """Record a completed transaction."""
        self.total_revenue += amount
        self.total_sessions += 1
        self.items_sold += items_count