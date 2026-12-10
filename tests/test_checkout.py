"""Тести кошика та оформлення замовлення."""
import allure
import pytest

from utils.config import Messages, Products
from utils.data_generator import Customer


@allure.epic("TechStore")
@allure.feature("Кошик і оформлення замовлення")
class TestCheckout:

    @allure.story("Кошик")
    @allure.title("Доданий товар відображається у кошику")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_added_product_is_in_cart(self, logged_in, cart_page):
        logged_in.add_product_to_cart(Products.BOLT_T_SHIRT)
        logged_in.open_cart()
        assert cart_page.is_opened()
        assert cart_page.get_product_names() == [Products.BOLT_T_SHIRT]

    @allure.story("Валідація форми доставки")
    @allure.title("Форма доставки без імені показує помилку")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_checkout_requires_first_name(self, logged_in, cart_page,
                                          checkout_page, customer):
        logged_in.add_product_to_cart(Products.BACKPACK)
        logged_in.open_cart()
        cart_page.click_checkout()
        checkout_page.fill_shipping_info(Customer(
            first_name="",
            last_name=customer.last_name,
            postal_code=customer.postal_code,
        ))
        checkout_page.click_continue()
        assert Messages.FIRST_NAME_REQUIRED in \
            checkout_page.get_error_message()

    @allure.story("Розрахунок суми")
    @allure.title("Загальна сума = сума товарів + податок")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_order_total_is_calculated_correctly(self, logged_in, cart_page,
                                                 checkout_page, customer):
        products = [Products.BACKPACK, Products.BIKE_LIGHT]
        for product in products:
            logged_in.add_product_to_cart(product)
        logged_in.open_cart()
        cart_page.click_checkout()
        checkout_page.fill_shipping_info(customer)
        checkout_page.click_continue()

        assert sorted(checkout_page.get_overview_product_names()) == \
            sorted(products)
        item_total = checkout_page.get_item_total()
        tax = checkout_page.get_tax()
        assert checkout_page.get_total() == pytest.approx(item_total + tax)
