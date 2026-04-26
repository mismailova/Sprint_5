from selenium.webdriver.common.by import By

class AuthorizationLocators:
    LOGIN_AND_REGISTER_BUTTON = By.XPATH, '//*[text()="Вход и регистрация"]' # Кнопка на главной в неавторизованной зоне
    NO_ACCOUNT = By.XPATH, '//*[text()="Нет аккаунта"]' # Кнопка в модалке "Войти"
    EMAIL = By.XPATH, '//input[@name="email"]' # Поле Email в модалке "Войти"
    PASSWORD = By.XPATH, '//*[@placeholder="Пароль"]' # Пароль в модалке "Войти"
    SUBMIT_PASSWORD = By.XPATH, '//*[@placeholder="Повторите пароль"]' # Подтверждение пароля в модалке "Войти"
    CREATE_ACCOUNT = By.XPATH, '//*[text()="Создать аккаунт"]' # Кнопка в модалке "Войти"
    ERROR_EMAIL_INPUT = By.XPATH, '//div[contains(@class, "inputError")]/input[@name="email"]' # Поле email с валидацией
    ERROR_PASSWORD_INPUT = By.XPATH, '//div[contains(@class, "inputError")]/input[@name="password"]' # Поле пароля с валидацией
    ERROR_SUBMIT_PASSWORD_INPUT = By.XPATH, '//div[contains(@class, "inputError")]/input[@name="submitPassword"]' # Поле подтверждения пароля с валидацией
    ERROR_REGISTRATION_TEXT = By.XPATH, '//span[text()="Ошибка"]' # Текст ошибки для поля email
    LOGIN_BUTTON = By.XPATH, '//button[text()="Войти"]' # Кнопка "Войти"
    LOGOUT_BUTTON = By.XPATH, '//button[text()="Выйти"]' # Кнопка "Выйти"

class ProfileLocators:
    AVATAR = By.XPATH, '//*[@class="circleSmall"]' # Кнопка аватара
    USERNAME = By.XPATH, '//*[@class="profileText name"]' # Имя пользователя

class CreateAdvLocators:
    CREATE_ADV_BUTTON = By.XPATH, '//*[text()="Разместить объявление"]' # Кнопка "Разместить объявление"
    MODAL_WINDOW_UNAUTHORIZED = By.XPATH, '//form[contains(@class, "popUp_shell")]' # Модальное окно для авторизации при создании объявления
    MODAL_WINDOW_UNAUTHORIZED_TITLE = By.XPATH, '//*[text()="Чтобы разместить объявление, авторизуйтесь"]'
    NEW_ADV_PAGE = By.XPATH, '//*[text()="Новое объявление"]' # Страница создания объявления
    PRODUCT_NAME = By.XPATH, '//*[@placeholder="Название"]' # Поле ввода названия товара
    PRODUCT_DESCRIPTION = By.XPATH, '//*[@placeholder="Описание товара"]' # Поле ввода описания товара
    PRODUCT_PRICE = By.XPATH, '//*[@placeholder="Стоимость"]' # Поле ввода стоимости товара
    PRODUCT_CATEGORY_BUTTON = By.XPATH, '//input[@value="Авто"]/following::button[@type="button"]' # Иконка для раскрытия списка категорий
    PRODUCT_CATEGORY_ITEM = By.XPATH, '//button/span[text()="Книги"]'
    CITY_BUTTON = By.XPATH, '//input[@value="Москва"]/following::button[@type="button"]' # Иконка для раскрытия списка городов
    CITY_ITEM = By.XPATH, '//button/span[text()="Екатеринбург"]'
    CONDITION = By.XPATH, '//input[@value="Б/У"]/following::div[contains(@class, "radioUnput")]' # Состояние Б/У
    PUBLISH_BUTTON = By.XPATH, '//button[text()="Опубликовать"]' # Кнопка "Опубликовать"
    USER_ADV = By.XPATH, '//div[contains(@class, "profilePage_listningBlock")][.//h1[text()="Мои объявления"]]//div[@class="card"]' # Карточки в разделе "Мои объявления"