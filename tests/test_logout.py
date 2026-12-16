from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *

BASE_URL = "https://qa-desk.education-services.ru/"
EXISTING_EMAIL = "really.95@bk.ru"
EXISTING_PASSWORD = "Qwerty123"  # замените на реальный пароль


def test_logout_success(driver):
    # Авторизация
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(EXISTING_EMAIL)
    driver.find_element(*PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
    driver.find_element(*LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))

    # Логаут
    driver.find_element(*LOGOUT_BUTTON).click()

    # Проверка: аватар и имя исчезли, появилась кнопка «Вход и регистрация»
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LOGIN_REG_BUTTON))
    assert not driver.find_elements(*USER_AVATAR), "Аватар не должен отображаться после логаута"
    assert not driver.find_elements(*USER_NAME), "Имя не должно отображаться после логаута"
    assert driver.find_element(*LOGIN_REG_BUTTON).is_displayed()
