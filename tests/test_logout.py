
from selenium.webdriver.support import expected_conditions
from locators_test_yandex.locators import PageElements


class TestLogout:
    def test_logout_user(self, driver, wait):
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.EMAIL_INPUT)).send_keys("yatest1234@mail.ru")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.PASSWORD_INPUT)).send_keys("testtest753951")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN_2)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGOUT_BTN)).click()
        
        login_btn_visible = wait.until(expected_conditions.visibility_of_element_located(PageElements.LOGIN_BTN)).is_displayed()
        assert login_btn_visible
