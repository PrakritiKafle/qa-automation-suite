import pytest

from utils.data import PRODUCTS


@pytest.mark.smoke
@pytest.mark.regression
def test_add_single_item_updates_badge(inventory_page):
    inventory_page.add_to_cart(PRODUCTS["backpack"])
    assert inventory_page.cart_count() == 1


@pytest.mark.regression
def test_add_multiple_items_updates_badge(inventory_page):
    inventory_page.add_to_cart(PRODUCTS["backpack"])
    inventory_page.add_to_cart(PRODUCTS["bike_light"])
    assert inventory_page.cart_count() == 2


@pytest.mark.regression
def test_cart_lists_added_items(inventory_page, cart_page):
    inventory_page.add_to_cart(PRODUCTS["backpack"])
    inventory_page.add_to_cart(PRODUCTS["bolt_tshirt"])
    inventory_page.open_cart()
    assert sorted(cart_page.item_names()) == sorted(
        [PRODUCTS["backpack"], PRODUCTS["bolt_tshirt"]]
    )


@pytest.mark.regression
def test_remove_from_inventory_page_clears_badge(inventory_page):
    inventory_page.add_to_cart(PRODUCTS["backpack"])
    inventory_page.remove_from_cart(PRODUCTS["backpack"])
    assert inventory_page.cart_count() == 0


@pytest.mark.regression
def test_remove_item_inside_cart(inventory_page, cart_page):
    inventory_page.add_to_cart(PRODUCTS["backpack"])
    inventory_page.add_to_cart(PRODUCTS["bike_light"])
    inventory_page.open_cart()
    cart_page.remove(PRODUCTS["backpack"])
    assert cart_page.item_names() == [PRODUCTS["bike_light"]]


@pytest.mark.regression
def test_cart_persists_after_continue_shopping(inventory_page, cart_page):
    inventory_page.add_to_cart(PRODUCTS["backpack"])
    inventory_page.open_cart()
    cart_page.continue_shopping()
    assert inventory_page.cart_count() == 1
