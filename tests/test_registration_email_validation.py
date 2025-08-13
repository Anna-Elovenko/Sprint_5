import uuid
from selenium.webdriver.support import expected_conditions
from locators_test_yandex.locators import PageElements


class TestRegistrationInvalidEmail:

    def test_registration_with_invalid_email(self, driver, wait):
        invalid_email = f"test_{uuid.uuid4().hex[:8]}"

        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.NO_ACCOUNT_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.EMAIL_INPUT)).send_keys(invalid_email)
        wait.until(expected_conditions.element_to_be_clickable(PageElements.PASSWORD_INPUT)).send_keys("testtest")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.REPEAT_PASSWORD)).send_keys("testtest")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.CREATE_ACCOUNT_BTN)).click()

        assert wait.until(expected_conditions.presence_of_element_located(PageElements.EMAIL_ERROR_MESSAGE)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.EMAIL_INPUT_ERROR_WRAPPER)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.PASSWORD_INPUT_ERROR_WRAPPER)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.CONFIRM_PASSWORD_INPUT_ERROR_WRAPPER)).is_displayed()
