"""Тести каталогу товарів: кошик і сортування."""
import allure
import pytest

from utils.config import Products


@allure.epic("TechStore")
@allure.feature("Каталог товарів")
class TestInventory:

    @allure.story("Кошик")
    @allure.title("Додавання двох товарів збільшує лічильник кошика до 2")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_add_products_updates_cart_badge(self, logged_in):
        logged_in.add_product_to_cart(Products.BACKPACK)
        logged_in.add_product_to_cart(Products.BIKE_LIGHT)
        assert logged_in.get_cart_count() == 2

    @allure.story("Кошик")
    @allure.title("Видалення товару з каталогу очищує лічильник кошика")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_remove_product_clears_cart_badge(self, logged_in):
        logged_in.add_product_to_cart(Products.BACKPACK)
        logged_in.remove_product_from_cart(Products.BACKPACK)
        assert logged_in.get_cart_count() == 0

    @allure.story("Сортування")
    @allure.title("Сортування за ціною: від найдешевшого до найдорожчого")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_sort_by_price_low_to_high(self, logged_in):
        logged_in.sort_by(logged_in.SORT_PRICE_ASC)
        prices = logged_in.get_product_prices()
        assert prices == sorted(prices), f"Ціни не впорядковані: {prices}"

    @allure.story("Сортування")
    @allure.title("Сортування за назвою: від Z до A")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_sort_by_name_z_to_a(self, logged_in):
        logged_in.sort_by(logged_in.SORT_NAME_DESC)
        names = logged_in.get_product_names()
        assert names == sorted(names, reverse=True), \
            f"Назви не впорядковані Z→A: {names}"
