from selenium.webdriver.support import expected_conditions
from locators_test_yandex.locators import PageElements

class TestLogin:

    def test_login(self,driver,wait) :
        
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN)).click()
        wait.until(expected_conditions.element_to_be_clickable(PageElements.EMAIL_INPUT)).send_keys("yatest1234@mail.ru")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.PASSWORD_INPUT)).send_keys("testtest753951")
        wait.until(expected_conditions.element_to_be_clickable(PageElements.LOGIN_BTN_2)).click()
        
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.USER_PHOTO)).is_displayed()
        assert wait.until(expected_conditions.presence_of_element_located(PageElements.USER_NAME)).text == "User."
