import reflex as rx


def sidebar_item(text: str, icon: str, href: str, active: bool = False) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon(
                icon, class_name=rx.cond(active, "text-white", "text-gray-500"), size=20
            ),
            rx.el.span(text, class_name="font-medium"),
            class_name=rx.cond(
                active,
                "flex items-center gap-3 px-4 py-3 bg-indigo-600 text-white rounded-xl transition-colors",
                "flex items-center gap-3 px-4 py-3 text-gray-600 hover:bg-indigo-50 hover:text-indigo-600 rounded-xl transition-colors",
            ),
        ),
        href=href,
        class_name="w-full",
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("coffee", class_name="text-indigo-600", size=28),
                rx.el.h1("CaféManager", class_name="text-xl font-bold text-gray-900"),
                class_name="flex items-center gap-3 px-4 py-6 mb-6 border-b border-gray-100",
            ),
            rx.el.nav(
                sidebar_item("Dashboard", "layout-dashboard", "/admin"),
                sidebar_item("Menu Items", "utensils", "/admin/menu"),
                sidebar_item("Orders", "clipboard-list", "#"),
                sidebar_item("Settings", "settings", "#"),
                class_name="flex flex-col gap-2 px-2",
            ),
            class_name="h-full flex flex-col",
        ),
        class_name="hidden md:flex w-64 flex-col bg-white border-r border-gray-200 h-screen sticky top-0",
    )