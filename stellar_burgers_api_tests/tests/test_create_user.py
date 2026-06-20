import pytest
import requests
import allure
from data.config import REGISTER_URL, DELETE_USER_URL
from data.helpers import generate_user_data


class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        user_data = generate_user_data()
        response = requests.post(REGISTER_URL, json=user_data)

        assert response.status_code == 200
        assert response.json()["success"] is True

        token = response.json()["accessToken"]
        requests.delete(DELETE_USER_URL, headers={"Authorization": token})

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_duplicate_user(self, new_user):
        user_data = {
            "email": new_user["email"],
            "password": new_user["password"],
            "name": new_user["name"]
        }
        response = requests.post(REGISTER_URL, json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без поля email")
    def test_create_user_without_email(self):
        user_data = {"password": "testpass123", "name": "TestUser"}
        response = requests.post(REGISTER_URL, json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False

    @allure.title("Создание пользователя без поля password")
    def test_create_user_without_password(self):
        user_data = {"email": "nopass@yandex.ru", "name": "TestUser"}
        response = requests.post(REGISTER_URL, json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False

    @allure.title("Создание пользователя без поля name")
    def test_create_user_without_name(self):
        user_data = generate_user_data()
        del user_data["name"]
        response = requests.post(REGISTER_URL, json=user_data)

        assert response.status_code == 403
        assert response.json()["success"] is False