import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *
from tests.config import BASE_URL, EXISTING_EMAIL, EXISTING_PASSWORD
from tests.utils import safe_click


@pytest.fixture(scope="function")
def driver():
    options = Options()

    # Явный путь к chromedriver.exe (Windows)
    chromedriver_path = r"C:\Program Files\chromedriver\chromedriver-win64\chromedriver.exe"
    if os.path.exists(chromedriver_path):
        service = Service(executable_path=chromedriver_path)
    else:
        service = Service()

    # Запуск с видимым окном для стабильной отрисовки React
    # options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Фикстура, возвращающая уже авторизованный драйвер."""
    driver.get(BASE_URL)
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#root > div"))
    )
    safe_click(driver, LOGIN_REG_BUTTON)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(EXISTING_EMAIL)
    driver.find_element(*PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
    safe_click(driver, LOGIN_BUTTON)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))
    yield driver
