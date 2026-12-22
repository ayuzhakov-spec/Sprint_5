import time
import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *
from config import BASE_URL, EXISTING_EMAIL, PASSWORD
from utils import safe_click


def generate_email():
    timestamp = int(time.time())
    random_str = "".join(random.choices(string.ascii_lowercase, k=5))
    return f"test_{timestamp}_{random_str}@example.com"


class TestRegistration:

    def test_registration_success(self, driver):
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

    def test_registration_invalid_email(self, driver):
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

    def test_registration_existing_user(self, driver):
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON)).click()

        driver.find_element(*EMAIL_INPUT).send_keys(EXISTING_EMAIL)
        driver.find_element(*PASSWORD_INPUT).send_keys(PASSWORD)
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(PASSWORD)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ERROR_MESSAGE))
        assert driver.find_element(*ERROR_MESSAGE).text == "Ошибка"
