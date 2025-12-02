import reflex as rx
from app.states.table_state import TableState, Table
from app.states.auth_state import AuthState
from app.states.order_state import OrderState
from app.states.analytics_state import AnalyticsState
from app.components.sidebar import sidebar
from app.components.header import header


def status_badge(status: str) -> rx.Component:
    return rx.el.span(
        status,
        class_name=rx.match(
            status,
            (
                "Vacant",
                "bg-green-100 text-green-800 px-2.5 py-0.5 rounded-full text-xs font-medium border border-green-200",
            ),
            (
                "Occupied",
                "bg-red-100 text-red-800 px-2.5 py-0.5 rounded-full text-xs font-medium border border-red-200",
            ),
            "bg-gray-100 text-gray-800 px-2.5 py-0.5 rounded-full text-xs font-medium",
        ),
    )


def table_card(table: Table) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(table["name"], class_name="text-lg font-bold text-gray-900"),
                rx.el.div(
                    rx.el.span(
                        f"{table['type']} • {table['capacity']} Seats",
                        class_name="text-sm text-gray-500",
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="mb-3",
            ),
            status_badge(table["status"]),
            class_name="flex justify-between items-start mb-4",
        ),
        rx.cond(
            table["status"] == "Occupied",
            rx.el.div(
                rx.el.div(
                    rx.icon("clock", size=14, class_name="text-gray-400 mr-2"),
                    rx.el.span("Since: ", class_name="text-xs text-gray-500 mr-1"),
                    rx.moment(
                        table["session_start"],
                        format="HH:mm",
                        class_name="text-xs font-medium text-gray-900",
                    ),
                    class_name="flex items-center mb-2",
                ),
                rx.el.div(
                    rx.icon("timer", size=14, class_name="text-gray-400 mr-2"),
                    rx.el.span("Elapsed: ", class_name="text-xs text-gray-500 mr-1"),
                    rx.moment(
                        table["session_start"],
                        from_now=True,
                        class_name="text-xs font-medium text-gray-900",
                    ),
                    class_name="flex items-center mb-4",
                ),
            ),
        ),
        rx.el.div(
            rx.cond(
                table["status"] == "Vacant",
                rx.el.button(
                    "Mark Occupied",
                    on_click=lambda: TableState.toggle_status(table["id"]),
                    class_name="flex-1 bg-white border border-gray-300 text-gray-700 hover:bg-gray-50 py-2 rounded-lg text-sm font-medium transition-colors",
                ),
                rx.el.div(
                    rx.el.button(
                        "View Bill",
                        on_click=lambda: TableState.open_checkout(table),
                        class_name="flex-1 bg-indigo-600 text-white hover:bg-indigo-700 py-2 rounded-lg text-sm font-medium transition-colors shadow-sm",
                    ),
                    class_name="flex gap-2 w-full",
                ),
            ),
            rx.el.button(
                rx.icon("qr-code", size=18),
                on_click=lambda: TableState.open_qr_code(table),
                class_name="p-2 text-indigo-600 hover:bg-indigo-50 rounded-lg border border-indigo-100 transition-colors ml-2",
            ),
            rx.cond(
                table["status"] == "Vacant",
                rx.el.button(
                    rx.icon("trash-2", size=18),
                    on_click=lambda: TableState.delete_table(table["id"]),
                    class_name="p-2 text-red-600 hover:bg-red-50 rounded-lg border border-red-100 transition-colors ml-2",
                ),
            ),
            class_name="flex items-center mt-auto pt-4 border-t border-gray-100",
        ),
        class_name="bg-white p-5 rounded-xl shadow-sm border border-gray-200 hover:shadow-md transition-shadow flex flex-col h-full relative overflow-hidden",
    )


def stats_card(title: str, value: str, icon: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, size=24, class_name=f"text-{color}-600"),
            class_name=f"w-12 h-12 rounded-full bg-{color}-100 flex items-center justify-center mb-4",
        ),
        rx.el.h3(title, class_name="text-sm font-medium text-gray-500 mb-1"),
        rx.el.p(value, class_name="text-2xl font-bold text-gray-900"),
        class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-200",
    )


def checkout_dialog() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-50"
            ),
            rx.radix.primitives.dialog.content(
                rx.cond(
                    TableState.selected_table,
                    rx.el.div(
                        rx.el.div(
                            rx.radix.primitives.dialog.title(
                                f"Bill: {TableState.selected_table_name}",
                                class_name="text-xl font-bold text-gray-900",
                            ),
                            rx.radix.primitives.dialog.close(
                                rx.el.button(
                                    rx.icon("x", size=20),
                                    on_click=TableState.close_checkout,
                                    class_name="text-gray-400 hover:text-gray-500",
                                )
                            ),
                            class_name="flex justify-between items-center mb-6",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.h4(
                                    "Order Items",
                                    class_name="font-medium text-gray-900 mb-3",
                                ),
                                rx.el.div(
                                    rx.foreach(
                                        TableState.table_order_items,
                                        lambda item: rx.el.div(
                                            rx.el.div(
                                                rx.el.span(
                                                    f"{item['quantity']}x",
                                                    class_name="font-medium text-gray-900 mr-3 w-6",
                                                ),
                                                rx.el.span(
                                                    item["name"],
                                                    class_name="text-gray-700",
                                                ),
                                                class_name="flex items-center",
                                            ),
                                            rx.el.span(
                                                f"₹{item['total']:.2f}",
                                                class_name="font-medium text-gray-900",
                                            ),
                                            class_name="flex justify-between py-2 border-b border-gray-50 last:border-0",
                                        ),
                                    ),
                                    rx.cond(
                                        TableState.table_order_items.length() == 0,
                                        rx.el.p(
                                            "No items ordered",
                                            class_name="text-gray-400 italic text-sm py-2",
                                        ),
                                    ),
                                    class_name="bg-gray-50 rounded-lg p-4 mb-4 max-h-48 overflow-y-auto",
                                ),
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.el.span(
                                        "Subtotal (Items)", class_name="text-gray-600"
                                    ),
                                    rx.el.span(
                                        f"₹{TableState.bill_details['items_total']:.2f}",
                                        class_name="font-medium",
                                    ),
                                    class_name="flex justify-between mb-2 text-sm",
                                ),
                                rx.el.div(
                                    rx.el.span(
                                        f"Time Charge ({TableState.bill_details['duration_minutes']} min)",
                                        class_name="text-gray-600",
                                    ),
                                    rx.el.span(
                                        f"₹{TableState.bill_details['time_charge']:.2f}",
                                        class_name="font-medium",
                                    ),
                                    class_name="flex justify-between mb-2 text-sm",
                                ),
                                rx.el.div(
                                    rx.el.span(
                                        "Total Amount",
                                        class_name="text-lg font-bold text-gray-900",
                                    ),
                                    rx.el.span(
                                        f"₹{TableState.bill_details['total']:.2f}",
                                        class_name="text-lg font-bold text-indigo-600",
                                    ),
                                    class_name="flex justify-between pt-4 border-t border-gray-200 mt-2",
                                ),
                                class_name="space-y-1",
                            ),
                        ),
                        rx.el.div(
                            rx.el.button(
                                "Confirm Payment & Clear Table",
                                on_click=TableState.process_payment,
                                class_name="w-full bg-green-600 text-white py-3 rounded-xl font-bold hover:bg-green-700 transition-colors shadow-sm mt-8",
                            ),
                            class_name="mt-auto",
                        ),
                    ),
                    rx.el.div("No table selected"),
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white p-6 rounded-2xl shadow-xl w-full max-w-md z-50",
            ),
        ),
        open=TableState.show_checkout_dialog,
        on_open_change=TableState.close_checkout,
    )


def add_table_dialog() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-50"
            ),
            rx.radix.primitives.dialog.content(
                rx.el.div(
                    rx.el.div(
                        rx.radix.primitives.dialog.title(
                            "Add New Table",
                            class_name="text-xl font-bold text-gray-900",
                        ),
                        rx.radix.primitives.dialog.close(
                            rx.el.button(
                                rx.icon("x", size=20),
                                on_click=TableState.toggle_add_dialog,
                                class_name="text-gray-400 hover:text-gray-500",
                            )
                        ),
                        class_name="flex justify-between items-center mb-6",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.label(
                                "Table Name",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                on_change=TableState.set_new_table_name,
                                placeholder="e.g., Table 1",
                                class_name="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500",
                                default_value=TableState.new_table_name,
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Type",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.select(
                                rx.foreach(
                                    TableState.table_types,
                                    lambda t: rx.el.option(t, value=t),
                                ),
                                value=TableState.new_table_type,
                                on_change=TableState.set_new_table_type,
                                class_name="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 bg-white",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Capacity",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                type="number",
                                on_change=TableState.set_new_table_capacity,
                                class_name="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500",
                                default_value=TableState.new_table_capacity.to_string(),
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.button(
                            "Create Table",
                            on_click=TableState.add_table,
                            class_name="w-full bg-indigo-600 text-white py-2.5 rounded-lg hover:bg-indigo-700 font-medium transition-colors",
                        ),
                    ),
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white p-6 rounded-2xl shadow-xl w-full max-w-md z-50",
            ),
        ),
        open=TableState.show_add_dialog,
        on_open_change=TableState.toggle_add_dialog,
    )


def qr_code_dialog() -> rx.Component:
    qr_data = TableState.qr_code_data
    qr_image_url = (
        f"https://api.qrserver.com/v1/create-qr-code/?size=200x200&data={qr_data}"
    )
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-50"
            ),
            rx.radix.primitives.dialog.content(
                rx.cond(
                    TableState.selected_table,
                    rx.el.div(
                        rx.el.div(
                            rx.radix.primitives.dialog.title(
                                f"QR Code for {TableState.selected_table_name}",
                                class_name="text-xl font-bold text-gray-900",
                            ),
                            rx.radix.primitives.dialog.close(
                                rx.el.button(
                                    rx.icon("x", size=20),
                                    on_click=TableState.close_qr_code,
                                    class_name="text-gray-400 hover:text-gray-500",
                                )
                            ),
                            class_name="flex justify-between items-center mb-6",
                        ),
                        rx.el.div(
                            rx.el.img(
                                src=qr_image_url,
                                alt="QR Code",
                                class_name="w-48 h-48 mx-auto border-4 border-white shadow-lg rounded-lg",
                            ),
                            class_name="bg-gray-50 p-8 rounded-xl mb-6 flex justify-center",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Scan to access menu and order.",
                                class_name="text-center text-gray-500 text-sm mb-4",
                            ),
                            rx.el.div(
                                rx.el.input(
                                    read_only=True,
                                    class_name="w-full bg-gray-50 border border-gray-200 rounded px-3 py-2 text-sm text-gray-600 font-mono",
                                    default_value=qr_data,
                                    key=qr_data,
                                ),
                                class_name="mb-4",
                            ),
                            rx.el.button(
                                "Download / Print",
                                class_name="w-full bg-gray-900 text-white py-2.5 rounded-lg hover:bg-black font-medium transition-colors flex items-center justify-center gap-2",
                                on_click=rx.window_alert(
                                    "Printing functionality would be implemented here."
                                ),
                            ),
                        ),
                    ),
                    rx.el.div("No table selected"),
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white p-6 rounded-2xl shadow-xl w-full max-w-sm z-50",
            ),
        ),
        open=TableState.show_qr_dialog,
        on_open_change=TableState.close_qr_code,
    )


def admin_dashboard() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.main(
            header(),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Dashboard", class_name="text-2xl font-bold text-gray-900 mb-6"
                    ),
                    rx.el.div(
                        stats_card(
                            "Total Revenue",
                            f"₹{AnalyticsState.total_revenue:.2f}",
                            "indian-rupee",
                            "green",
                        ),
                        stats_card(
                            "Active Orders",
                            OrderState.active_orders_count.to_string(),
                            "shopping-bag",
                            "blue",
                        ),
                        stats_card(
                            "Completed Sessions",
                            AnalyticsState.total_sessions.to_string(),
                            "users",
                            "purple",
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8",
                    ),
                    rx.el.div(
                        rx.el.h2(
                            "Tables Overview",
                            class_name="text-xl font-bold text-gray-900",
                        ),
                        rx.el.button(
                            rx.icon("plus", size=20, class_name="mr-2"),
                            "Add Table",
                            on_click=TableState.toggle_add_dialog,
                            class_name="flex items-center bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition-colors font-medium shadow-sm hover:shadow",
                        ),
                        class_name="flex justify-between items-center mb-6",
                    ),
                ),
                rx.el.div(
                    rx.foreach(TableState.tables, table_card),
                    class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6",
                ),
                rx.cond(
                    TableState.tables.length() == 0,
                    rx.el.div(
                        rx.icon(
                            "layout-grid", size=48, class_name="text-gray-300 mb-4"
                        ),
                        rx.el.h3(
                            "No tables found",
                            class_name="text-lg font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Get started by adding your first table.",
                            class_name="text-gray-500 mt-1",
                        ),
                        class_name="flex flex-col items-center justify-center py-20 border-2 border-dashed border-gray-200 rounded-xl bg-gray-50/50",
                    ),
                ),
                add_table_dialog(),
                qr_code_dialog(),
                checkout_dialog(),
                class_name="p-6 sm:p-8 max-w-[1600px] mx-auto",
            ),
            class_name="flex-1 bg-gray-50 overflow-auto",
        ),
        class_name="flex h-screen w-full font-['Inter']",
    )