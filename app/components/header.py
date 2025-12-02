import reflex as rx
from app.states.auth_state import AuthState


def header() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Table Management", class_name="text-lg font-semibold text-gray-800"
                ),
                class_name="flex items-center",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.p(
                            "Admin User", class_name="text-sm font-medium text-gray-700"
                        ),
                        rx.el.p(
                            "Manager", class_name="text-xs text-gray-500 text-right"
                        ),
                        class_name="flex flex-col mr-3",
                    ),
                    rx.el.div(
                        rx.icon("user", class_name="text-gray-600", size=20),
                        class_name="h-10 w-10 bg-gray-100 rounded-full flex items-center justify-center border border-gray-200",
                    ),
                    class_name="flex items-center border-r border-gray-200 pr-4 mr-4",
                ),
                rx.el.button(
                    rx.icon(
                        "log-out",
                        class_name="text-gray-500 hover:text-red-600 transition-colors",
                        size=20,
                    ),
                    on_click=AuthState.logout,
                    title="Logout",
                ),
                class_name="flex items-center",
            ),
            class_name="flex items-center justify-between w-full px-6 py-4 bg-white border-b border-gray-200 shadow-sm",
        ),
        class_name="w-full",
    )