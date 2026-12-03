import allure
from helpers import create_order


class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth(self, user, ingredients):
        response = create_order({"ingredients": ingredients[:2]}, token=user["token"])
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert body["order"]["number"] > 0

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, ingredients):
        response = create_order({"ingredients": ingredients[:2]})

        assert response.status_code == 200
        assert response.json()["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, user):
        response = create_order({}, token=user["token"])

        assert response.status_code == 400
        assert response.json()["success"] is False
        assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_invalid_hash(self, user):
        response = create_order(
            {"ingredients": ["60d3b41abdacab0026a733c6_invalid"]},
            token=user["token"],
        )

        assert response.status_code == 500
