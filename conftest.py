import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    options = Options()
    
    # Указываем реальный путь к Snap-бинарнику Chromium
    if os.path.exists("/snap/bin/chromium"):
        options.binary_location = "/snap/bin/chromium"
    elif os.path.exists("/snap/bin/chromium-browser"):
        options.binary_location = "/snap/bin/chromium-browser"
    
    # Обязательные параметры для работы в контейнере
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    
    # Важно для Snap: отдельная папка профиля вне песочницы
    options.add_argument("--user-data-dir=/tmp/chrome-test-profile")
    os.makedirs("/tmp/chrome-test-profile", exist_ok=True)
    
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()
