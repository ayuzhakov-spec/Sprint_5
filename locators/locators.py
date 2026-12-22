from selenium.webdriver.common.by import By

# --- Общие элементы ---
APP_CONTAINER = (By.CSS_SELECTOR, "div.App_app__GuJBs")
HEADER_SHELL = (By.CSS_SELECTOR, "div.header_shell__zicGj")
LOGIN_REG_BUTTON = (By.XPATH, "//button[contains(., 'Вход и регистрация')]")
PLACE_AD_BUTTON = (By.XPATH, "//button[contains(., 'Разместить объявление')]")

# --- Футер ---
DOCS_LINK = (By.XPATH, "//a[contains(@class, 'App_link__NUOGZ') and contains(., 'Документация')]")
ABOUT_LINK = (By.XPATH, "//a[contains(@class, 'App_link__NUOGZ') and contains(., 'О нас')]")
RULES_LINK = (By.XPATH, "//a[contains(@class, 'App_link__NUOGZ') and contains(., 'Правила платформы')]")

# --- Модальное окно ---
MODAL = (By.CSS_SELECTOR, "div.HomePage_modal__z5dU8")
MODAL_FORM = (By.CSS_SELECTOR, "form.popup_shell__LuyqR")
MODAL_TITLE = (By.CSS_SELECTOR, "div.popup_titleRow__M7tgg h1")
MODAL_CLOSE_BTN = (By.CSS_SELECTOR, "button.popup_XBtn__uEwob")

# --- Поля формы входа/регистрации ---
EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
REPEAT_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='submitPassword']")
LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(., 'Нет аккаунта')]")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(., 'Создать аккаунт')]")
ALREADY_HAVE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(., 'Уже есть аккаунт')]")

# --- Ошибки ---
# Ищем по тексту "Ошибка", так как хэш-классы в React могут меняться
ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Ошибка')]")
ERROR_INPUT_WRAPPER = (By.CSS_SELECTOR, "div[class*='inputError']")

# --- Шапка после входа ---
USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
USER_NAME = (By.CSS_SELECTOR, "div.columnsSmall h3")
LOGOUT_BUTTON = (By.XPATH, "//button[contains(., 'Выйти')]")

# --- Профиль ---
PROFILE_SHELL = (By.CSS_SELECTOR, "div.profilePage_shell__8JVbq")
MY_ADS_BLOCK = (By.XPATH, "//div[contains(@class, 'profilePage_listingBlock')][.//h1[contains(., 'Мои объявления')]]")

# --- Страница создания объявления ---
CREATE_LISTING_SHELL = (By.CSS_SELECTOR, "form.createListing_shell__J5EA7")
CREATE_LISTING_TITLE = (By.CSS_SELECTOR, "h1.createListing_title__IrfrH")
AD_NAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='Название']")
AD_DESCRIPTION_INPUT = (By.CSS_SELECTOR, "textarea[placeholder='Описание товара']")
AD_PRICE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Стоимость']")

# --- Dropdown ---
DROPDOWN_CONTAINER = (By.CSS_SELECTOR, "div.dropDownMenu_dropMenu__sbhZt")
DROPDOWN_BTN = (By.CSS_SELECTOR, "button.dropDownMenu_btn__o8ARs")
DROPDOWN_OPTIONS = (By.CSS_SELECTOR, "div.dropDownMenu_options__CmrRW")
DROPDOWN_OPTION_BY_TEXT = lambda text: (By.XPATH, f"//div[contains(@class, 'dropDownMenu_options')]//button[.//span[contains(text(), '{text}')]]")

# --- Radio ---
CONDITION_NEW = (By.XPATH, "//label[contains(., 'Новый')]")
CONDITION_USED = (By.XPATH, "//label[contains(., 'Б/У')]")

# --- Кнопка публикации ---
PUBLISH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

# --- Карточка объявления ---
AD_CARD = (By.CSS_SELECTOR, "div.card")
AD_CARD_TITLE = (By.CSS_SELECTOR, "div.card div.about h2")
AD_CARD_CITY = (By.CSS_SELECTOR, "div.card div.about h3")
AD_CARD_PRICE = (By.CSS_SELECTOR, "div.card div.price h2")
AD_CARD_EDIT_BUTTON = (By.CSS_SELECTOR, "div.card button.editButton")
