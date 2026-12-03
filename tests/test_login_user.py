import allure
import pytest
from helpers import login_user


class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user(self, user):
        response = login_user({"email": user["email"], "password": user["password"]})
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == user["email"]
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Вход с неверным {field}")
    @pytest.mark.parametrize("field", ["email", "password"])
    def test_login_wrong_credentials(self, user, field):
        payload = {"email": user["email"], "password": user["password"]}
        payload[field] = f"wrong_{payload[field]}"
        response = login_user(payload)

        assert response.status_code == 401
        assert response.json()["success"] is False
        assert response.json()["message"] == "email or password are incorrect"
