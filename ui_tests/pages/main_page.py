from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
import time

class MainPage(BasePage):

    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']")
    INGREDIENT = (By.XPATH, "(//a[contains(@class,'BurgerIngredient_ingredient')])[1]")
    MODAL = (By.XPATH, "//section[contains(@class,'Modal_modal')]")
    MODAL_CLOSE = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class,'Modal_modal_overlay')]")
    INGREDIENT_COUNTER = (By.XPATH, "(//p[contains(@class,'counter_counter__num')])[1]")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    CONSTRUCTOR_BASKET = (By.XPATH, "//section[contains(@class,'BurgerConstructor_basket')]")
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//h2[contains(@class,'Modal_modal__title')]")

    def go_to_constructor(self):
        self.click_element(self.CONSTRUCTOR_LINK)

    def go_to_order_feed(self):
        self.click_element(self.ORDER_FEED_LINK)

    def click_ingredient(self):
        self.click_element(self.INGREDIENT)

    def is_modal_visible(self):
        return self.find_element(self.MODAL).is_displayed()

    def close_modal(self):
        """Закрытие модалки через клик на оверлей или Escape"""
        try:
          
            overlay = self.driver.find_element(By.XPATH, "//div[contains(@class,'Modal_modal_overlay')]")
            overlay.click()
        except:
            
            self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        time.sleep(0.5)

    def add_ingredient(self):
        """Добавление ингредиента через drag-and-drop"""
        ingredient = self.wait.until(EC.visibility_of_element_located(self.INGREDIENT))
        basket = self.wait.until(EC.visibility_of_element_located(self.CONSTRUCTOR_BASKET))

        actions = ActionChains(self.driver)
        actions.drag_and_drop(ingredient, basket).perform()
        time.sleep(0.5)

    def get_ingredient_counter(self):
        try:
            counter_text = self.get_text(self.INGREDIENT_COUNTER)
            return int(counter_text) if counter_text else 0
        except Exception:
            return 0

    def place_order(self):
        self.click_element(self.PLACE_ORDER_BUTTON)

    def get_order_number_from_modal(self):
        """Получить номер заказа из модального окна подтверждения"""
        try:
            number_element = self.wait.until(EC.visibility_of_element_located(self.ORDER_NUMBER_IN_MODAL))
            return number_element.text
        except:
            return None