from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.data import valid_user


def login(page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.login(
        valid_user["username"],
        valid_user["password"]
    )


def test_products_displayed(page):

    login(page)

    inventory_page = InventoryPage(page)

    assert inventory_page.get_product_count() > 0


def test_add_product_to_cart(page):

    login(page)

    inventory_page = InventoryPage(page)

    inventory_page.add_product_to_cart()

    assert inventory_page.get_cart_count() == "1"


def test_remove_product_from_cart(page):

    login(page)

    inventory_page = InventoryPage(page)

    inventory_page.add_product_to_cart()

    inventory_page.remove_product_from_cart()

    assert inventory_page.get_cart_count() == "0"