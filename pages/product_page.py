from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_to_basket(self):
        add_button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        add_button.click()

    def should_be_success_message_with_correct_product_name(self):
        expected_name = self.get_product_name()
        actual_name = self.browser.find_element(*ProductPageLocators.SUCCESS_MESSAGE).text
        assert expected_name == actual_name, \
            f"Product name in success message '{actual_name}' does not match page title '{expected_name}'"

    def should_be_basket_total_equal_to_product_price(self):
        expected_price = self.get_product_price()
        actual_price = self.browser.find_element(*ProductPageLocators.BASKET_TOTAL).text
        assert expected_price == actual_price, \
            f"Basket total '{actual_price}' does not match product price '{expected_price}'"

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), \
            "Success message is presented, but should not be"

    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text
