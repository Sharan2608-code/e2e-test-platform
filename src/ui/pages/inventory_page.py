class InventoryPage:
    def __init__(self, page):
        self.page = page

        # Locators
        self.add_to_cart_btn = "#add-to-cart-sauce-labs-backpack"
        self.cart_icon = ".shopping_cart_link"

    def add_product_to_cart(self):
        """Add one product to cart"""
        self.page.click(self.add_to_cart_btn)

    def go_to_cart(self):
        """Navigate to cart"""
        self.page.click(self.cart_icon)
