import pytest

from utils.data import CHECKOUT_INFO, PRODUCTS


def go_to_checkout(inventory_page, cart_page, *product_keys):
    for key in product_keys:
        inventory_page.add_to_cart(PRODUCTS[key])
    inventory_page.open_cart()
    cart_page.checkout()


@pytest.mark.smoke
@pytest.mark.regression
def test_end_to_end_purchase(inventory_page, cart_page, checkout_page):
    go_to_checkout(inventory_page, cart_page, "backpack")
    checkout_page.fill_info(**{
        "first": CHECKOUT_INFO["first"],
        "last": CHECKOUT_INFO["last"],
        "postal": CHECKOUT_INFO["zip"],
    })
    checkout_page.finish()
    assert "Thank you for your order" in checkout_page.confirmation_text()


@pytest.mark.regression
def test_order_total_math_is_correct(inventory_page, cart_page, checkout_page):
    go_to_checkout(inventory_page, cart_page, "backpack", "bike_light")
    checkout_page.fill_info(
        CHECKOUT_INFO["first"], CHECKOUT_INFO["last"], CHECKOUT_INFO["zip"]
    )
    assert checkout_page.subtotal() == pytest.approx(29.99 + 9.99)
    assert checkout_page.total() == pytest.approx(
        checkout_page.subtotal() + checkout_page.tax(), abs=0.01
    )


@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize(
    "first, last, postal, expected_error",
    [
        ("", "Kafle", "44600", "First Name is required"),
        ("Prakriti", "", "44600", "Last Name is required"),
        ("Prakriti", "Kafle", "", "Postal Code is required"),
    ],
    ids=["no-first-name", "no-last-name", "no-postal-code"],
)
def test_checkout_form_validation(
    inventory_page, cart_page, checkout_page, first, last, postal, expected_error
):
    go_to_checkout(inventory_page, cart_page, "backpack")
    checkout_page.fill_info(first, last, postal)
    assert expected_error in checkout_page.error_message()


@pytest.mark.regression
def test_back_home_after_order_resets_cart(inventory_page, cart_page, checkout_page):
    go_to_checkout(inventory_page, cart_page, "backpack")
    checkout_page.fill_info(
        CHECKOUT_INFO["first"], CHECKOUT_INFO["last"], CHECKOUT_INFO["zip"]
    )
    checkout_page.finish()
    checkout_page.click(checkout_page.BACK_HOME)
    assert inventory_page.cart_count() == 0
