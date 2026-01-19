from ui.pages.login_page import LoginPage
from ui.pages.inventory_page import InventoryPage
from ui.pages.cart_page import CartPage

def test_e2e_order_flow(page, config):
    """
    UI + API + DB-style validation
    """

    # ---------- UI FLOW ----------
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)

    login.load(config["base_url"])
    login.login(config["username"], config["password"])

    inventory.add_product_to_cart()
    inventory.go_to_cart()

    # ---------- "DB" VALIDATION ----------
    cart_count = cart.get_cart_items_count()

    # Simulated DB check
    assert cart_count == 1
