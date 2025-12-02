import reflex as rx
from app.states.menu_state import MenuState
from app.states.order_state import OrderState
from app.models import MenuItem


def menu_item_card(item: MenuItem) -> rx.Component:
    item_id_str = item["id"].to_string()
    qty = OrderState.cart.get(item_id_str, 0)
    return rx.el.div(
        rx.cond(
            item["image_url"] != "",
            rx.image(
                src=rx.get_upload_url(item["image_url"]),
                class_name="w-full h-40 object-cover rounded-t-xl",
                alt=item["name"],
            ),
            rx.el.div(
                rx.icon("utensils", size=32, class_name="text-gray-300"),
                class_name="w-full h-40 bg-gray-100 rounded-t-xl flex items-center justify-center",
            ),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3(item["name"], class_name="font-bold text-gray-900"),
                rx.el.span(
                    f"₹{item['price']}", class_name="text-indigo-600 font-semibold"
                ),
                class_name="flex justify-between items-start mb-1",
            ),
            rx.el.p(
                item["description"],
                class_name="text-sm text-gray-500 line-clamp-2 mb-4 h-10",
            ),
            rx.el.div(
                rx.cond(
                    OrderState.cart.contains(item_id_str),
                    rx.el.div(
                        rx.el.button(
                            rx.icon("minus", size=14),
                            on_click=OrderState.remove_from_cart(item["id"]),
                            class_name="w-8 h-8 flex items-center justify-center rounded-full bg-gray-100 hover:bg-gray-200 text-gray-700 transition-colors",
                        ),
                        rx.el.span(
                            qty.to_string(), class_name="w-8 text-center font-medium"
                        ),
                        rx.el.button(
                            rx.icon("plus", size=14),
                            on_click=OrderState.add_to_cart(item["id"]),
                            class_name="w-8 h-8 flex items-center justify-center rounded-full bg-indigo-100 hover:bg-indigo-200 text-indigo-700 transition-colors",
                        ),
                        class_name="flex items-center",
                    ),
                    rx.el.button(
                        "Add",
                        on_click=OrderState.add_to_cart(item["id"]),
                        class_name="w-full bg-white border border-gray-300 text-gray-700 hover:bg-gray-50 py-1.5 rounded-lg text-sm font-medium transition-colors",
                    ),
                ),
                class_name="mt-auto",
            ),
            class_name="p-4 flex flex-col flex-1",
        ),
        class_name="bg-white rounded-xl border border-gray-200 shadow-sm flex flex-col h-full",
    )


def cart_drawer() -> rx.Component:
    return rx.el.div(
        rx.cond(
            OrderState.cart_count > 0,
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            OrderState.cart_count.to_string(),
                            class_name="bg-white text-indigo-600 text-xs font-bold px-2 py-0.5 rounded-full mr-2",
                        ),
                        "Items in Cart",
                        class_name="text-white font-medium flex items-center",
                    ),
                    rx.el.button(
                        "View Cart & Order",
                        class_name="bg-white text-indigo-600 px-4 py-1.5 rounded-lg text-sm font-bold hover:bg-indigo-50 transition-colors",
                        on_click=OrderState.place_order,
                    ),
                    class_name="flex justify-between items-center max-w-md mx-auto",
                ),
                class_name="fixed bottom-4 left-4 right-4 bg-indigo-600 p-4 rounded-xl shadow-lg z-40 animate-in slide-in-from-bottom-4",
            ),
        )
    )


def success_dialog() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-50"
            ),
            rx.radix.primitives.dialog.content(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "check_check",
                            class_name="text-green-500 w-16 h-16 mb-4 mx-auto",
                        ),
                        rx.el.h2(
                            "Order Placed!",
                            class_name="text-2xl font-bold text-center text-gray-900 mb-2",
                        ),
                        rx.el.p(
                            "Your order has been sent to the kitchen. Sit back and relax!",
                            class_name="text-center text-gray-500 mb-6",
                        ),
                        rx.el.button(
                            "Okay",
                            on_click=OrderState.close_success_message,
                            class_name="w-full bg-gray-900 text-white py-3 rounded-xl font-bold hover:bg-black transition-colors",
                        ),
                        class_name="bg-white p-8 rounded-2xl shadow-xl w-full max-w-sm",
                    )
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 z-50 outline-none",
            ),
        ),
        open=OrderState.is_order_placed,
    )


def customer_app() -> rx.Component:
    return rx.el.div(
        rx.el.header(
            rx.el.div(
                rx.el.div(
                    rx.icon("coffee", class_name="text-indigo-600", size=24),
                    rx.el.h1(
                        "Café Menu", class_name="text-xl font-bold text-gray-900 ml-2"
                    ),
                ),
                rx.el.div(
                    rx.el.span("Table", class_name="text-gray-500 text-sm mr-1"),
                    rx.el.span(
                        OrderState.current_table_id,
                        class_name="font-bold text-gray-900",
                    ),
                    class_name="bg-gray-100 px-3 py-1 rounded-full",
                ),
                class_name="flex justify-between items-center px-4 py-3 bg-white border-b border-gray-200 sticky top-0 z-30",
            )
        ),
        rx.el.main(
            rx.foreach(
                MenuState.categories,
                lambda category: rx.el.div(
                    rx.el.h2(
                        category, class_name="text-lg font-bold text-gray-800 mb-4 mt-2"
                    ),
                    rx.el.div(
                        rx.foreach(
                            MenuState.items,
                            lambda item: rx.cond(
                                item["category"] == category,
                                menu_item_card(item),
                                rx.fragment(),
                            ),
                        ),
                        class_name="grid grid-cols-2 md:grid-cols-3 gap-4",
                    ),
                    class_name="mb-8",
                ),
            ),
            class_name="p-4 pb-24 max-w-3xl mx-auto",
        ),
        cart_drawer(),
        success_dialog(),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )