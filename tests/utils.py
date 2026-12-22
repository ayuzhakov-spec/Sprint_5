from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators.locators import MODAL_CLOSE_BTN


def safe_click(driver, locator, timeout=10):
    # Пытаемся закрыть модалку, если она есть и видима
    try:
        close_btn = WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable(MODAL_CLOSE_BTN)
        )
        driver.execute_script("arguments[0].click();", close_btn)
        # Ждём, пока модалка исчезнет
        WebDriverWait(driver, 5).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".HomePage_modal__z5dU8"))
        )
    except Exception:
        pass

    element = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)
