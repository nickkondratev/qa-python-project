import uuid
import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from data.config import BASE_URL, LOGIN_URL


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome")


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        d = webdriver.Chrome()
    elif browser == "firefox":
        d = webdriver.Firefox()
    else:
        raise ValueError(f"Неизвестный браузер: {browser}")

    d.maximize_window()
    d.get(BASE_URL)
    yield d
    d.quit()


@pytest.fixture
def auth_user(driver):
    unique = uuid.uuid4().hex[:8]
    email = f"test_{unique}@yandex.ru"
    password = f"pass_{unique}"
    name = f"User_{unique}"

    requests.post(
        "https://stellarburgers.education-services.ru/api/auth/register",
        json={"email": email, "password": password, "name": name}
    )

    driver.get(LOGIN_URL)
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@class,'input__textfield')]"))).send_keys(email)
    driver.find_elements(By.XPATH, "//input[contains(@class,'input__textfield')]")[1].send_keys(password)
    driver.find_element(By.XPATH, "//button[text()='Войти']").click()
    wait.until(EC.url_to_be(BASE_URL + "/"))

    yield {"email": email, "password": password}

    resp = requests.post(
        "https://stellarburgers.education-services.ru/api/auth/login",
        json={"email": email, "password": password}
    )
    token = resp.json().get("accessToken")
    if token:
        requests.delete(
            "https://stellarburgers.education-services.ru/api/auth/user",
            headers={"Authorization": token}
        )