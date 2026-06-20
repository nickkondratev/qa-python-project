import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage

class TestMainFunctionality:

    @allure.title("Переход по клику на Конструктор")
    def test_click_constructor(self, driver):
        page = MainPage(driver)
        page.go_to_order_feed()
        page.go_to_constructor()

        assert driver.current_url == "https://stellarburgers.education-services.ru/"

    @allure.title("Переход по клику на Лента заказов")
    def test_click_order_feed(self, driver):
        page = MainPage(driver)
        page.go_to_order_feed()

        assert "feed" in driver.current_url

    @allure.title("Клик на ингредиент открывает всплывающее окно")
    def test_click_ingredient_opens_modal(self, driver):
        page = MainPage(driver)
        page.click_ingredient()

        assert page.is_modal_visible()

    @allure.title("Закрытие всплывающего окна кликом по крестику")
    def test_close_modal(self, driver):
        page = MainPage(driver)
        page.click_ingredient()
        page.close_modal()

        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located(
                (By.XPATH, "//div[contains(@class,'Modal_modal__container')]")
            )
        )
        assert True

    @allure.title("При добавлении ингредиента счётчик увеличивается")
    def test_ingredient_counter_increases(self, driver, auth_user):
        page = MainPage(driver)
        counter_before = page.get_ingredient_counter()
        page.add_ingredient()
        counter_after = page.get_ingredient_counter()

        assert counter_after > counter_before