from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def safe_click(driver, locator, timeout=10):
    # Если на странице есть модалка — попробуй её закрыть, но не блокируй клик
    try:
        modal = driver.find_element(By.CSS_SELECTOR, ".HomePage_modal__z5dU8")
        if modal.is_displayed():
            driver.execute_script("arguments[0].remove();", modal)
    except Exception:
        pass

    element = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)
