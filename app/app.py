import reflex as rx
from app.pages.login import login_page
from app.pages.admin_dashboard import admin_dashboard
from app.pages.menu_dashboard import menu_dashboard
from app.pages.customer_app import customer_app
from app.states.auth_state import AuthState
from app.states.table_state import TableState
from app.states.order_state import OrderState


def login_route() -> rx.Component:
    return login_page()


def admin_route() -> rx.Component:
    return rx.el.div(
        admin_dashboard(), on_mount=[AuthState.check_login, TableState.load_tables]
    )


def menu_route() -> rx.Component:
    return rx.el.div(menu_dashboard(), on_mount=[AuthState.check_login])


def customer_route() -> rx.Component:
    return rx.el.div(customer_app(), on_mount=[OrderState.set_table_id])


def index() -> rx.Component:
    return rx.el.div(on_mount=rx.redirect("/login"))


app = rx.App(
    theme=rx.theme(appearance="light"),
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap"
    ],
)
app.add_page(index, route="/")
app.add_page(login_route, route="/login")
app.add_page(admin_route, route="/admin")
app.add_page(menu_route, route="/admin/menu")
app.add_page(customer_route, route="/table/[table_id]")