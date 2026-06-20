import allure
import requests
from data.config import LOGIN_URL


class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, new_user):
        payload = {"email": new_user["email"], "password": new_user["password"]}
        response = requests.post(LOGIN_URL, json=payload)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert "accessToken" in response.json()

    @allure.title("Вход с неверным логином и паролем")
    def test_login_wrong_credentials(self):
        payload = {"email": "wrong@yandex.ru", "password": "wrongpass"}
        response = requests.post(LOGIN_URL, json=payload)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"