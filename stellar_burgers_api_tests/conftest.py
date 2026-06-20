import pytest
import requests
from data.config import REGISTER_URL, LOGIN_URL, DELETE_USER_URL
from data.helpers import generate_user_data


@pytest.fixture
def new_user():
    user_data = generate_user_data()
    response = requests.post(REGISTER_URL, json=user_data)
    token = response.json()["accessToken"]

    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": token
    }

    requests.delete(DELETE_USER_URL, headers={"Authorization": token})


@pytest.fixture
def logged_in_user(new_user):
    response = requests.post(LOGIN_URL, json={
        "email": new_user["email"],
        "password": new_user["password"]
    })
    token = response.json()["accessToken"]
    return {**new_user, "accessToken": token}