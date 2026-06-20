from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrderFeedPage(BasePage):

    TOTAL_COUNT = (By.XPATH, "(//p[contains(@class,'OrderFeed_number')])[1]")
    TODAY_COUNT = (By.XPATH, "(//p[contains(@class,'OrderFeed_number')])[2]")
    IN_PROGRESS_SECTION = (By.XPATH, "//ul[contains(@class,'OrderFeed_orderListReady')]//li")

    def get_total_count(self):
        return int(self.get_text(self.TOTAL_COUNT))

    def get_today_count(self):
        return int(self.get_text(self.TODAY_COUNT))

    def get_in_progress(self):
        return self.find_element(self.IN_PROGRESS_SECTION).text