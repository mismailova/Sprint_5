import data
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorizationLocators, ProfileLocators


class TestUserLogin:

    def test_user_login_success(self, driver):
        driver.get(data.URL)
        driver.find_element(*AuthorizationLocators.LOGIN_AND_REGISTER_BUTTON).click()
        driver.find_element(*AuthorizationLocators.EMAIL).send_keys(data.EXISTED_EMAIL)
        driver.find_element(*AuthorizationLocators.PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ProfileLocators.AVATAR))

        assert 'login' in driver.current_url
        assert driver.find_element(*ProfileLocators.AVATAR).is_displayed()
        assert driver.find_element(*ProfileLocators.USERNAME).text == "User."
