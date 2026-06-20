import allure
import requests
from data.config import ORDERS_URL, VALID_INGREDIENTS, INVALID_INGREDIENT


class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, logged_in_user):
        headers = {"Authorization": logged_in_user["accessToken"]}
        payload = {"ingredients": VALID_INGREDIENTS}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        payload = {"ingredients": VALID_INGREDIENTS}
        response = requests.post(ORDERS_URL, json=payload)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, logged_in_user):
        headers = {"Authorization": logged_in_user["accessToken"]}
        payload = {"ingredients": VALID_INGREDIENTS}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 200
        assert "order" in response.json()

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, logged_in_user):
        headers = {"Authorization": logged_in_user["accessToken"]}
        payload = {"ingredients": []}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 400
        assert response.json()["success"] is False

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_hash(self, logged_in_user):
        headers = {"Authorization": logged_in_user["accessToken"]}
        payload = {"ingredients": [INVALID_INGREDIENT]}
        response = requests.post(ORDERS_URL, json=payload, headers=headers)

        assert response.status_code == 500