from selenium.webdriver.support import expected_conditions
from locators_test_yandex.locators import PageElements


class TestRegistrationExistingUser:

    def test_registration_with_existing_email(self, driver, wait):
        
        existing_email = "yatest1234@mail.ru"
        password = "testtest753951"
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.NO_ACCOUNT_BTN)).click()

        
        wait.until(expected_conditions.element_to_be_clickable(PageElements.EMAIL_INPUT)).send_keys(existing_email)
        wait.until(expected_conditions.element_to_be_clickable(PageElements.PASSWORD_INPUT)).send_keys(password)
        wait.until(expected_conditions.element_to_be_clickable(PageElements.REPEAT_PASSWORD)).send_keys(password)
        wait.until(expected_conditions.element_to_be_clickable(PageElements.CREATE_ACCOUNT_BTN)).click()

        
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.EMAIL_ERROR_MESSAGE)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.EMAIL_INPUT_ERROR_WRAPPER)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.PASSWORD_INPUT_ERROR_WRAPPER)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.CONFIRM_PASSWORD_INPUT_ERROR_WRAPPER)).is_displayed()
