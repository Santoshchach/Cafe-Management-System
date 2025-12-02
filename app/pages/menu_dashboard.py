import reflex as rx
from app.states.menu_state import MenuState
from app.components.sidebar import sidebar
from app.components.header import header
from app.models import MenuItem


def menu_item_row(item: MenuItem) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.cond(
                item["image_url"] != "",
                rx.image(
                    src=rx.get_upload_url(item["image_url"]),
                    class_name="h-12 w-12 rounded-lg object-cover",
                    alt=item["name"],
                ),
                rx.el.div(
                    rx.icon("image", class_name="text-gray-300"),
                    class_name="h-12 w-12 rounded-lg bg-gray-100 flex items-center justify-center",
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.div(item["name"], class_name="text-sm font-medium text-gray-900"),
                rx.el.div(
                    item["description"],
                    class_name="text-sm text-gray-500 truncate max-w-xs",
                ),
            ),
            class_name="px-6 py-4",
        ),
        rx.el.td(
            rx.el.span(
                item["category"],
                class_name="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-indigo-100 text-indigo-800",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(f"₹{item['price']:.2f}", class_name="text-sm text-gray-900"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.button(
                rx.icon("trash-2", size=18),
                class_name="text-red-600 hover:text-red-900",
                on_click=lambda: MenuState.delete_item(item["id"]),
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
    )


def add_menu_dialog() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-50"
            ),
            rx.radix.primitives.dialog.content(
                rx.el.div(
                    rx.el.div(
                        rx.radix.primitives.dialog.title(
                            "Add Menu Item",
                            class_name="text-xl font-bold text-gray-900",
                        ),
                        rx.radix.primitives.dialog.close(
                            rx.el.button(
                                rx.icon("x", size=20),
                                on_click=MenuState.toggle_add_dialog,
                                class_name="text-gray-400 hover:text-gray-500",
                            )
                        ),
                        class_name="flex justify-between items-center mb-6",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.label(
                                "Item Name",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                placeholder="e.g., Latte",
                                on_change=MenuState.set_new_item_name,
                                class_name="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500",
                                default_value=MenuState.new_item_name,
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Description",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.textarea(
                                placeholder="Brief description...",
                                on_change=MenuState.set_new_item_desc,
                                class_name="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500",
                                default_value=MenuState.new_item_desc,
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.div(
                                    rx.el.label(
                                        "Price (₹)",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.input(
                                        type="number",
                                        on_change=MenuState.set_new_item_price,
                                        default_value=MenuState.new_item_price.to_string(),
                                        class_name="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500",
                                    ),
                                    class_name="flex-1",
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Category",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.select(
                                        rx.foreach(
                                            MenuState.categories,
                                            lambda c: rx.el.option(c, value=c),
                                        ),
                                        on_change=MenuState.set_new_item_category,
                                        value=MenuState.new_item_category,
                                        class_name="w-full px-3 py-2 border border-gray-300 rounded-lg bg-white focus:ring-2 focus:ring-indigo-500",
                                    ),
                                    class_name="flex-1",
                                ),
                                class_name="flex gap-4 mb-4",
                            )
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Image",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.upload.root(
                                rx.el.div(
                                    rx.icon(
                                        "cloud-upload",
                                        class_name="w-8 h-8 text-gray-400 mb-2",
                                    ),
                                    rx.el.p(
                                        "Click to upload image",
                                        class_name="text-sm text-gray-600",
                                    ),
                                    class_name="flex flex-col items-center justify-center p-4 border-2 border-dashed border-gray-300 rounded-lg bg-gray-50 hover:bg-gray-100 cursor-pointer",
                                ),
                                id="menu_upload",
                                accept={"image/*": [".png", ".jpg", ".jpeg"]},
                                max_files=1,
                                multiple=False,
                            ),
                            rx.el.div(
                                rx.foreach(
                                    rx.selected_files("menu_upload"),
                                    lambda file: rx.el.p(
                                        file, class_name="text-xs text-gray-500 mt-1"
                                    ),
                                ),
                                class_name="min-h-[20px]",
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.button(
                            "Save Item",
                            on_click=[
                                MenuState.handle_upload(
                                    rx.upload_files(upload_id="menu_upload")
                                ),
                                MenuState.add_item,
                            ],
                            class_name="w-full bg-indigo-600 text-white py-2.5 rounded-lg hover:bg-indigo-700 font-medium transition-colors",
                        ),
                    ),
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white p-6 rounded-2xl shadow-xl w-full max-w-md z-50",
            ),
        ),
        open=MenuState.show_add_dialog,
        on_open_change=MenuState.toggle_add_dialog,
    )


def menu_dashboard() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.main(
            header(),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Menu Management", class_name="text-2xl font-bold text-gray-900"
                    ),
                    rx.el.button(
                        rx.icon("plus", size=20, class_name="mr-2"),
                        "Add Item",
                        on_click=MenuState.toggle_add_dialog,
                        class_name="flex items-center bg-indigo-600 text-white px-4 py-2 rounded-lg hover:bg-indigo-700 transition-colors font-medium shadow-sm hover:shadow",
                    ),
                    class_name="flex justify-between items-center mb-8",
                ),
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th(
                                    "Image",
                                    class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Item Details",
                                    class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Category",
                                    class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Price",
                                    class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Actions",
                                    class_name="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                            ),
                            class_name="bg-gray-50 border-b border-gray-200",
                        ),
                        rx.el.tbody(
                            rx.foreach(MenuState.items, menu_item_row),
                            class_name="bg-white divide-y divide-gray-200",
                        ),
                        class_name="min-w-full divide-y divide-gray-200",
                    ),
                    class_name="bg-white rounded-xl border border-gray-200 overflow-hidden shadow-sm",
                ),
                add_menu_dialog(),
                class_name="p-6 sm:p-8 max-w-[1600px] mx-auto",
            ),
            class_name="flex-1 bg-gray-50 overflow-auto",
        ),
        class_name="flex h-screen w-full font-['Inter']",
    )