from ui.pages.login_page import LoginPage
from ui.pages.inventory_page import InventoryPage



def test_add_product_to_cart(page, config):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    # Login
    login_page.load(config["base_url"])
    login_page.login(config["username"], config["password"])

    # Add product to cart
    inventory_page.add_product_to_cart()
    inventory_page.go_to_cart()

    # Validate cart page
    assert "cart" in page.url
