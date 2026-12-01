import pytest
from tests.api.helpers import generate_user, register_user, delete_user, get_ingredients


@pytest.fixture
def user():
    data = generate_user()
    response = register_user(data)
    assert response.status_code == 200, f"Не удалось создать пользователя: {response.text}"

    token = response.json()["accessToken"]
    yield {
        "email": data["email"],
        "password": data["password"],
        "name": data["name"],
        "token": token,
    }
    delete_user(token)


@pytest.fixture
def ingredients():
    response = get_ingredients()
    assert response.status_code == 200
    return [item["_id"] for item in response.json()["data"]]
