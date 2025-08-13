import uuid
from selenium.webdriver.support import expected_conditions
from locators_test_yandex.locators import PageElements


class TestSuccessfulRegistration:

    def test_successful_registration(self, driver, wait):
        unique_email = f"test_{uuid.uuid4().hex[:8]}@mail.ru"
        password = "testtest"

        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.NO_ACCOUNT_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.EMAIL_INPUT)).send_keys(unique_email)
        wait.until(expected_conditions.element_to_be_clickable(PageElements.PASSWORD_INPUT)).send_keys(password)
        wait.until(expected_conditions.element_to_be_clickable(PageElements.REPEAT_PASSWORD)).send_keys(password)
        wait.until(expected_conditions.element_to_be_clickable(PageElements.CREATE_ACCOUNT_BTN)).click()

        assert wait.until(expected_conditions.element_to_be_clickable(PageElements.USER_PHOTO)).is_displayed()
