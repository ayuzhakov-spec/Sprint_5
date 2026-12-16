import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *

BASE_URL = "https://qa-desk.education-services.ru/"
EXISTING_EMAIL = "really.95@bk.ru"
EXISTING_PASSWORD = "Qwerty123"


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.binary_location = "/usr/bin/chromium-browser"  # путь к Chromium в Codespaces
    options.add_argument("--headless=new")                 # без графического интерфейса
    options.add_argument("--no-sandbox")                   # обязательно для контейнеров
    options.add_argument("--disable-dev-shm-usage")        # решает проблемы с памятью
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Фикстура, которая возвращает уже авторизованный драйвер."""
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(EXISTING_EMAIL)
    driver.find_element(*PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
    driver.find_element(*LOGIN_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))
    yield driver
    driver.quit()
