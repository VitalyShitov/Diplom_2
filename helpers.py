import uuid

import allure
import requests

BASE_URL = "https://stellarburgers.education-services.ru/api"


@allure.step("Генерируем данные пользователя")
def generate_user():
    return {
        "email": f"qa-{uuid.uuid4().hex[:10]}@yandex.ru",
        "password": f"P@ssw0rd-{uuid.uuid4().hex[:8]}",
        "name": f"User{uuid.uuid4().hex[:5]}",
    }


@allure.step("Регистрируем пользователя")
def register_user(payload):
    return requests.post(f"{BASE_URL}/auth/register", json=payload)


@allure.step("Логинимся")
def login_user(payload):
    return requests.post(f"{BASE_URL}/auth/login", json=payload)


@allure.step("Удаляем пользователя")
def delete_user(token):
    return requests.delete(f"{BASE_URL}/auth/user", headers={"Authorization": token})


@allure.step("Получаем список ингредиентов")
def get_ingredients():
    return requests.get(f"{BASE_URL}/ingredients")


@allure.step("Создаём заказ")
def create_order(payload, token=None):
    headers = {"Authorization": token} if token else {}
    return requests.post(f"{BASE_URL}/orders", json=payload, headers=headers)
