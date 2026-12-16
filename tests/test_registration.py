import time
import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *

BASE_URL = "https://qa-desk.education-services.ru/"
PASSWORD = "Password123!"


def generate_email():
    timestamp = int(time.time())
    random_str = ''.join(random.choices(string.ascii_lowercase, k=5))
    return f"test_{timestamp}_{random_str}@example.com"


def test_registration_success(driver):
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

    email = generate_email()
    driver.find_element(*EMAIL_INPUT).send_keys(email)
    driver.find_element(*PASSWORD_INPUT).send_keys(PASSWORD)
    driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(PASSWORD)
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

    # Проверка: переход на главную, аватар и имя User
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))
    assert driver.find_element(*USER_NAME).is_displayed(), "Имя пользователя не отображается"
    assert driver.find_element(*PLACE_AD_BUTTON).is_displayed()


def test_registration_invalid_email(driver):
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

    driver.find_element(*EMAIL_INPUT).send_keys("invalid_email")
    driver.find_element(*PASSWORD_INPUT).send_keys(PASSWORD)
    driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(PASSWORD)
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_MESSAGE))
    assert driver.find_element(*ERROR_MESSAGE).text == "Ошибка"
    assert len(driver.find_elements(*ERROR_INPUT_WRAPPER)) == 3


def test_registration_existing_user(driver):
    existing_email = "really.95@bk.ru"  # замените на реального существующего пользователя
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

    driver.find_element(*EMAIL_INPUT).send_keys(existing_email)
    driver.find_element(*PASSWORD_INPUT).send_keys(PASSWORD)
    driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(PASSWORD)
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_MESSAGE))
    assert driver.find_element(*ERROR_MESSAGE).text == "Ошибка"
