import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import *
from config import BASE_URL, EXISTING_EMAIL, EXISTING_PASSWORD
from utils import safe_click


class TestAdvertisement:

    def login(self, driver):
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(LOGIN_REG_BUTTON)).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(EMAIL_INPUT)).send_keys(EXISTING_EMAIL)
        driver.find_element(*PASSWORD_INPUT).send_keys(EXISTING_PASSWORD)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(USER_AVATAR))

    def test_create_ad_unauthorized(self, driver):
        driver.get(BASE_URL)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(PLACE_AD_BUTTON)).click()
        modal_title = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
            )
        )
        assert modal_title.is_displayed()

    def test_create_ad_authorized(self, driver):
        self.login(driver)
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(PLACE_AD_BUTTON)).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(CREATE_LISTING_TITLE))

        ad_title = "Тестовое объявление"
        driver.find_element(*AD_NAME_INPUT).send_keys(ad_title)
        driver.find_element(*AD_DESCRIPTION_INPUT).send_keys("Описание тестового объявления")
        driver.find_element(*AD_PRICE_INPUT).send_keys("1000")

        # Категория — клик по dropdown и выбор «Авто»
        category_dropdown = driver.find_element(*DROPDOWN_CONTAINER)
        category_dropdown.find_element(*DROPDOWN_BTN).click()
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(DROPDOWN_OPTION_BY_TEXT("Авто"))
        ).click()

        # Город — клик по dropdown и выбор «Москва»
        city_dropdown = driver.find_elements(*DROPDOWN_CONTAINER)[1]
        city_dropdown.find_element(*DROPDOWN_BTN).click()
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(DROPDOWN_OPTION_BY_TEXT("Москва"))
        ).click()

        # Radio «Новый»
        driver.find_element(*CONDITION_NEW).click()

        # Опубликовать
        driver.find_element(*PUBLISH_BUTTON).click()

        # Перейти в профиль
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(USER_AVATAR)).click()

        # Проверить, что объявление отображается в «Мои объявления»
        my_ads = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MY_ADS_BLOCK))
        assert ad_title in my_ads.text
