import data
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import AuthorizationLocators, ProfileLocators, CreateAdvLocators

class TestCreateAdv:

    def test_create_adv_by_unauthorized_user_shows_modal(self, driver):
        driver.get(data.URL)
        driver.find_element(*CreateAdvLocators.CREATE_ADV_BUTTON).click()

        assert driver.find_element(*CreateAdvLocators.MODAL_WINDOW_UNAUTHORIZED).is_displayed()
        assert driver.find_element(*CreateAdvLocators.MODAL_WINDOW_UNAUTHORIZED_TITLE).is_displayed()


    def test_create_adv_by_authorized_user_success(self, driver):
        driver.get(data.URL)
        driver.find_element(*AuthorizationLocators.LOGIN_AND_REGISTER_BUTTON).click()
        driver.find_element(*AuthorizationLocators.EMAIL).send_keys(data.EXISTED_EMAIL)
        driver.find_element(*AuthorizationLocators.PASSWORD).send_keys(data.PASSWORD)
        driver.find_element(*AuthorizationLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ProfileLocators.AVATAR))
        driver.find_element(*CreateAdvLocators.CREATE_ADV_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ProfileLocators.AVATAR))
        driver.find_element(*CreateAdvLocators.PRODUCT_NAME).send_keys(data.PRODUCT_NAME)
        driver.find_element(*CreateAdvLocators.PRODUCT_DESCRIPTION).send_keys(data.PRODUCT_DESCRIPTION)
        driver.find_element(*CreateAdvLocators.PRODUCT_PRICE).send_keys(data.PRODUCT_PRICE)
        driver.find_element(*CreateAdvLocators.PRODUCT_CATEGORY_BUTTON).click()
        driver.find_element(*CreateAdvLocators.PRODUCT_CATEGORY_ITEM).click()
        driver.find_element(*CreateAdvLocators.CITY_BUTTON).click()
        driver.find_element(*CreateAdvLocators.CITY_ITEM).click()
        driver.find_element(*CreateAdvLocators.CONDITION).click()
        driver.find_element(*CreateAdvLocators.PUBLISH_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.invisibility_of_element_located(CreateAdvLocators.PUBLISH_BUTTON))
        driver.find_element(*ProfileLocators.AVATAR).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(CreateAdvLocators.USER_ADV))

        all_cards = driver.find_elements(*CreateAdvLocators.USER_ADV)
        assert any(data.PRODUCT_NAME in card.text for card in all_cards)
