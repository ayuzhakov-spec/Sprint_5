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
        safe_click(driver, LOGIN_BUTTON)

        # --- ОТЛАДКА ---
        print("URL after login:", driver.current_url)
        print("USER_AVATAR found:", len(driver.find_elements(*USER_AVATAR)))
        print("USER_NAME found:", len(driver.find_elements(*USER_NAME)))
        driver.save_screenshot("debug_login_after.png")
        # ----------------

        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))
        assert driver.find_element(*USER_NAME).is_displayed()
        assert driver.find_element(*PLACE_AD_BUTTON).is_displayed()
