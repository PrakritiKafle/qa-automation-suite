import pytest


@pytest.mark.smoke
@pytest.mark.regression
def test_inventory_shows_six_products(inventory_page):
    assert inventory_page.product_count() == 6


@pytest.mark.regression
def test_sort_name_a_to_z(inventory_page):
    inventory_page.sort_by("az")
    names = inventory_page.product_names()
    assert names == sorted(names)


@pytest.mark.regression
def test_sort_name_z_to_a(inventory_page):
    inventory_page.sort_by("za")
    names = inventory_page.product_names()
    assert names == sorted(names, reverse=True)


@pytest.mark.regression
def test_sort_price_low_to_high(inventory_page):
    inventory_page.sort_by("lohi")
    prices = inventory_page.product_prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_sort_price_high_to_low(inventory_page):
    inventory_page.sort_by("hilo")
    prices = inventory_page.product_prices()
    assert prices == sorted(prices, reverse=True)
