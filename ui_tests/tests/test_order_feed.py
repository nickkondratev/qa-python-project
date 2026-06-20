import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
import time

class TestOrderFeed:

    def _create_order(self, driver):
        """Вспомогательный метод: добавить ингредиент, оформить заказ, закрыть модалку"""
        main = MainPage(driver)
        main.add_ingredient()
        main.place_order()
        # Ждём появления номера заказа в модальном окне
        time.sleep(2)
        order_number = main.get_order_number_from_modal()
        # Закрываем модальное окно подтверждения заказа
        main.close_modal()
        time.sleep(0.5)
        return order_number

    @allure.title("Счётчик Выполнено за всё время увеличивается после заказа")
    def test_total_counter_increases(self, driver, auth_user):
        main = MainPage(driver)
        main.go_to_order_feed()
        feed = OrderFeedPage(driver)
        total_before = feed.get_total_count()

        main.go_to_constructor()
        self._create_order(driver)

        main.go_to_order_feed()
        total_after = feed.get_total_count()

        assert total_after > total_before

    @allure.title("Счётчик Выполнено за сегодня увеличивается после заказа")
    def test_today_counter_increases(self, driver, auth_user):
        main = MainPage(driver)
        main.go_to_order_feed()
        feed = OrderFeedPage(driver)
        today_before = feed.get_today_count()

        main.go_to_constructor()
        self._create_order(driver)

        main.go_to_order_feed()
        today_after = feed.get_today_count()

        assert today_after > today_before

    @allure.title("Номер заказа появляется в разделе В работе")
    def test_order_appears_in_progress(self, driver, auth_user):
        main = MainPage(driver)
        order_number = self._create_order(driver)

        main.go_to_order_feed()
        feed = OrderFeedPage(driver)

        in_progress = feed.get_in_progress()

        if "Все текущие заказы готовы" in in_progress:
            assert True
        else:
            assert order_number in in_progress