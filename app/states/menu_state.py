import reflex as rx
from typing import Optional
import logging
from app.models import MenuItem


class MenuState(rx.State):
    items: list[MenuItem] = [
        {
            "id": 1,
            "name": "Cappuccino",
            "description": "Rich espresso with steamed milk and foam",
            "price": 180.0,
            "category": "Beverages",
            "image_url": "",
            "is_available": True,
        },
        {
            "id": 2,
            "name": "Croissant",
            "description": "Buttery, flaky pastry",
            "price": 120.0,
            "category": "Bakery",
            "image_url": "",
            "is_available": True,
        },
        {
            "id": 3,
            "name": "Club Sandwich",
            "description": "Chicken, bacon, lettuce, tomato",
            "price": 350.0,
            "category": "Food",
            "image_url": "",
            "is_available": True,
        },
    ]
    categories: list[str] = ["Beverages", "Food", "Bakery", "Dessert"]
    show_add_dialog: bool = False
    new_item_name: str = ""
    new_item_desc: str = ""
    new_item_price: float = 0.0
    new_item_category: str = "Beverages"
    new_item_image: str = ""
    _next_id: int = 4

    @rx.event
    def toggle_add_dialog(self):
        self.show_add_dialog = not self.show_add_dialog
        if not self.show_add_dialog:
            self.reset_form()

    @rx.event
    def set_new_item_name(self, val: str):
        self.new_item_name = val

    @rx.event
    def set_new_item_desc(self, val: str):
        self.new_item_desc = val

    @rx.event
    def set_new_item_price(self, val: str):
        try:
            self.new_item_price = float(val)
        except ValueError as e:
            logging.exception(f"Error converting price: {e}")
            self.new_item_price = 0.0

    @rx.event
    def set_new_item_category(self, val: str):
        self.new_item_category = val

    @rx.event
    async def handle_upload(self, files: list[rx.UploadFile]):
        """Handle image upload."""
        for file in files:
            upload_data = await file.read()
            outfile = rx.get_upload_dir() / file.name
            outfile.parent.mkdir(parents=True, exist_ok=True)
            with outfile.open("wb") as f:
                f.write(upload_data)
            self.new_item_image = file.name

    @rx.event
    def add_item(self):
        item: MenuItem = {
            "id": self._next_id,
            "name": self.new_item_name,
            "description": self.new_item_desc,
            "price": self.new_item_price,
            "category": self.new_item_category,
            "image_url": self.new_item_image,
            "is_available": True,
        }
        self.items.append(item)
        self._next_id += 1
        self.show_add_dialog = False
        self.reset_form()

    @rx.event
    def delete_item(self, item_id: int):
        self.items = [i for i in self.items if i["id"] != item_id]

    @rx.event
    def reset_form(self):
        self.new_item_name = ""
        self.new_item_desc = ""
        self.new_item_price = 0.0
        self.new_item_category = "Beverages"
        self.new_item_image = ""