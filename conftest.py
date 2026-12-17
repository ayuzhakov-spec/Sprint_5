import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *

BASE_URL = "https://qa-desk.education-services.ru/"
EXISTING_EMAIL = "really.95@bk.ru"
EXISTING_PASSWORD = "Qwerty123"


@pytest.fixture(scope="function")
def driver():
    options = Options()

    # Путь к установленному Chrome (Codespaces / Linux)
    if os.path.exists("/usr/bin/google-chrome-stable"):
        options.binary_location = "/usr/bin/google-chrome-stable"
    elif os.path.exists("/usr/bin/chromium"):
        options.binary_location = "/usr/bin/chromium"

    # Флаги для запуска без графического интерфейса (Codespaces)
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    service = Service(log_output="chromedriver.log")
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Фикстура, возвращающая уже авторизованный драйвер."""
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(EXISTING_EMAIL)
    driver.find_element(*PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
    driver.find_element(*LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))
    yield driver
