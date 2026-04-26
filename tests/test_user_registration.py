import data
import helpers
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorizationLocators, ProfileLocators


class TestUserRegistration:

    def test_user_registration_success(self, driver):
        driver.get(data.URL)
        driver.find_element(*AuthorizationLocators.LOGIN_AND_REGISTER_BUTTON).click()
        driver.find_element(*AuthorizationLocators.NO_ACCOUNT).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(AuthorizationLocators.EMAIL))
        driver.find_element(*AuthorizationLocators.EMAIL).send_keys(helpers.generate_valid_email())
        driver.find_element(*AuthorizationLocators.PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.SUBMIT_PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.CREATE_ACCOUNT).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ProfileLocators.AVATAR))

        assert 'regiatration' in driver.current_url
        assert driver.find_element(*ProfileLocators.AVATAR).is_displayed()
        assert driver.find_element(*ProfileLocators.USERNAME).text == "User."


    def test_user_registration_with_invalid_email_error(self, driver):
        driver.get(data.URL)
        driver.find_element(*AuthorizationLocators.LOGIN_AND_REGISTER_BUTTON).click()
        driver.find_element(*AuthorizationLocators.NO_ACCOUNT).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(AuthorizationLocators.EMAIL))
        driver.find_element(*AuthorizationLocators.EMAIL).send_keys(helpers.generate_invalid_email())
        driver.find_element(*AuthorizationLocators.PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.SUBMIT_PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.CREATE_ACCOUNT).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(AuthorizationLocators.ERROR_EMAIL_INPUT))

        assert driver.find_element(*AuthorizationLocators.ERROR_EMAIL_INPUT).is_displayed()
        assert driver.find_element(*AuthorizationLocators.ERROR_PASSWORD_INPUT).is_displayed()
        assert driver.find_element(*AuthorizationLocators.ERROR_SUBMIT_PASSWORD_INPUT).is_displayed()
        assert driver.find_element(*AuthorizationLocators.ERROR_REGISTRATION_TEXT).is_displayed()


    def test_existed_user_registration_error(self, driver):
        driver.get(data.URL)
        driver.find_element(*AuthorizationLocators.LOGIN_AND_REGISTER_BUTTON).click()
        driver.find_element(*AuthorizationLocators.NO_ACCOUNT).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(AuthorizationLocators.EMAIL))
        driver.find_element(*AuthorizationLocators.EMAIL).send_keys(data.EXISTED_EMAIL)
        driver.find_element(*AuthorizationLocators.PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.SUBMIT_PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.CREATE_ACCOUNT).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(AuthorizationLocators.ERROR_EMAIL_INPUT))

        assert driver.find_element(*AuthorizationLocators.ERROR_EMAIL_INPUT).is_displayed()
        assert driver.find_element(*AuthorizationLocators.ERROR_PASSWORD_INPUT).is_displayed()
        assert driver.find_element(*AuthorizationLocators.ERROR_SUBMIT_PASSWORD_INPUT).is_displayed()
        assert driver.find_element(*AuthorizationLocators.ERROR_REGISTRATION_TEXT).is_displayed()
