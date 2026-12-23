import pytest
import requests


@pytest.mark.parametrize(
    "user_id, name",
    [
        (1, "Leanne Graham"),
        (2, "Ervin Howell"),
        (3, "Clementine Bauch"),
    ],
)
def test_get_user(user_id, name):
    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{user_id}", timeout=10)

    assert response.status_code == 200

    user = response.json()
    assert user["id"] == user_id
    assert user["name"] == name


def test_get_user_not_found():
    response = requests.get("https://jsonplaceholder.typicode.com/users/999", timeout=10)

    assert response.status_code == 404