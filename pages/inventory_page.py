class InventoryPage:

    def __init__(self, page):

        self.page = page

        self.inventory_items = ".inventory_item"

        self.add_to_cart_button = "#add-to-cart-sauce-labs-backpack"

        self.remove_button = "#remove-sauce-labs-backpack"

        self.cart_badge = ".shopping_cart_badge"

    def get_product_count(self):

        return self.page.locator(self.inventory_items).count()

    def add_product_to_cart(self):

        self.page.click(self.add_to_cart_button)

    def remove_product_from_cart(self):

        self.page.click(self.remove_button)

    def get_cart_count(self):

        badge = self.page.locator(self.cart_badge)

        if badge.count() > 0:
            return badge.text_content()

        return "0"