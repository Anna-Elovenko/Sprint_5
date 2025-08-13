from selenium.webdriver.support import expected_conditions
from locators_test_yandex.locators import PageElements


class TestCreateAdNoLogin:
    def test_create_ad_as_no_authenticated_user(self, driver, wait):
        wait.until(expected_conditions.element_to_be_clickable(PageElements.POST_AD_BTN)).click()
        assert wait.until(expected_conditions.visibility_of_element_located(PageElements.HEADER_TEXT)).is_displayed()
               