from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *

BASE_URL = "https://qa-desk.education-services.ru/"
EXISTING_EMAIL = "really.95@bk.ru"
EXISTING_PASSWORD = "Qwerty123"  # замените на реальный пароль


def test_login_success(driver):
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(EXISTING_EMAIL)
    driver.find_element(*PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))
    assert driver.find_element(*USER_NAME).is_displayed()
    assert driver.find_element(*PLACE_AD_BUTTON).is_displayed()
