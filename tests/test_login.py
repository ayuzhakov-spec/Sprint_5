from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *
from config import BASE_URL, EXISTING_EMAIL, EXISTING_PASSWORD
from utils import safe_click


class TestLogin:

    def test_login_success(self, driver):
        driver.get(BASE_URL)
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#root > div"))
        )

        safe_click(driver, LOGIN_REG_BUTTON)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(EXISTING_EMAIL)
        driver.find_element(*PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)

        # --- ОТЛАДКА КНОПКИ ---
        btn = driver.find_element(*LOGIN_BUTTON)
        print("LOGIN_BUTTON displayed:", btn.is_displayed())
        print("LOGIN_BUTTON enabled:", btn.is_enabled())
        with open("debug_login_info.txt", "w", encoding="utf-8") as f:
            f.write(f"LOGIN_BUTTON displayed: {btn.is_displayed()}\n")
            f.write(f"LOGIN_BUTTON enabled: {btn.is_enabled()}\n")
        # ----------------------

        # Пробуем кликнуть через JS напрямую
        driver.execute_script("arguments[0].click();", btn)

        # Ждём, пока модалка закроется или появится аватар
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))
        assert driver.find_element(*USER_NAME).is_displayed()
        assert driver.find_element(*PLACE_AD_BUTTON).is_displayed()
