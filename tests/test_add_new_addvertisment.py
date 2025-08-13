from selenium.webdriver.support import expected_conditions
from locators_test_yandex.locators import PageElements


class TestCreateAd:

    def test_create_ad_as_authenticated_user(self, driver, wait):
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.EMAIL_INPUT)).send_keys("yatest1234@mail.ru")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.PASSWORD_INPUT)).send_keys("testtest753951")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN_2)).click()

        assert wait.until(expected_conditions.presence_of_element_located(PageElements.USER_PHOTO)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.USER_NAME)).is_displayed()

        wait.until(expected_conditions.element_to_be_clickable(PageElements.POST_AD_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.NAME_AD)).send_keys("Yandex")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.DESCRIPTION_AD)).send_keys("Yandex_Description")

        wait.until(expected_conditions.element_to_be_clickable(PageElements.PRICE_AD)).send_keys("15")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.CITY_DROPDOWN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.CATEGORY_FIRST_OPTION)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.CATEGORY_DROPDOWN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.CITY_FIRST_OPTION)).click()

        wait.until(expected_conditions.element_to_be_clickable(PageElements.RADIO_CONDITION_USED)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.PUBLISH_BTN)).click()
        wait.until(expected_conditions.presence_of_element_located(PageElements.APPLY_BUTTON))
        wait.until(expected_conditions.element_to_be_clickable(PageElements.USER_PHOTO)).click()

        edit_button = wait.until(expected_conditions.presence_of_element_located(PageElements.EDIT_BUTTON))
        assert edit_button.is_displayed()
        