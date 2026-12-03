import allure
import pytest
from helpers import generate_user, register_user


class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self):
        payload = generate_user()
        response = register_user(payload)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == payload["email"]
        assert body["user"]["name"] == payload["name"]
        assert "accessToken" in body
        assert "refreshToken" in body

    @allure.title("Создание уже зарегистрированного пользователя")
    def test_create_existing_user(self, user):
        payload = {
            "email": user["email"],
            "password": user["password"],
            "name": user["name"],
        }
        response = register_user(payload)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля: {field}")
    @pytest.mark.parametrize("field", ["email", "password", "name"])
    def test_create_user_missing_field(self, field):
        payload = generate_user()
        payload.pop(field)
        response = register_user(payload)

        assert response.status_code == 403
        assert response.json()["success"] is False
        assert response.json()["message"] == "Email, password and name are required fields"
