import reflex as rx
from app.states.auth_state import AuthState


def login_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("coffee", class_name="text-indigo-600 mx-auto mb-4", size=48),
                rx.el.h1(
                    "Café Manager",
                    class_name="text-2xl font-bold text-center text-gray-900 mb-2",
                ),
                rx.el.p(
                    "Sign in to access the admin dashboard",
                    class_name="text-center text-gray-500 mb-8",
                ),
                rx.el.div(
                    rx.el.label(
                        "Username",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        type="text",
                        placeholder="admin",
                        on_change=AuthState.set_username,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Password",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        type="password",
                        placeholder="••••••••",
                        on_change=AuthState.set_password,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all",
                    ),
                    class_name="mb-6",
                ),
                rx.cond(
                    AuthState.error_message != "",
                    rx.el.div(
                        rx.icon("badge_alert", size=16, class_name="mr-2"),
                        AuthState.error_message,
                        class_name="mb-4 p-3 bg-red-50 text-red-700 text-sm rounded-lg flex items-center",
                    ),
                ),
                rx.el.button(
                    "Sign In",
                    on_click=AuthState.login,
                    class_name="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-medium py-2.5 rounded-lg transition-colors shadow-sm hover:shadow",
                ),
                class_name="bg-white p-8 rounded-2xl shadow-xl w-full max-w-md border border-gray-100",
            ),
            class_name="flex flex-col items-center justify-center w-full max-w-md mx-auto",
        ),
        class_name="min-h-screen bg-gray-50 flex items-center justify-center p-4",
    )