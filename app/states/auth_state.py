import reflex as rx
from typing import Optional
from app.models import User


class AuthState(rx.State):
    username: str = ""
    password: str = ""
    user: Optional[User] = None
    is_authenticated: bool = False
    error_message: str = ""

    @rx.event
    def check_login(self):
        """Check if user is already logged in (persisted session)."""
        if not self.is_authenticated:
            return rx.redirect("/login")
        return None

    @rx.event
    def login(self):
        """Simple hardcoded login for Phase 1 demonstration."""
        if self.username == "admin" and self.password == "admin123":
            self.is_authenticated = True
            self.error_message = ""
            return rx.redirect("/admin")
        else:
            self.error_message = "Invalid username or password."

    @rx.event
    def logout(self):
        self.is_authenticated = False
        self.user = None
        return rx.redirect("/login")