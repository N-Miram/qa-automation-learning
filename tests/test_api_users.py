import requests


def test_get_user():
    response = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10)

    assert response.status_code == 200

    user = response.json()
    assert user["id"] == 1
    assert user["name"] == "Leanne Graham"


def test_get_user_not_found():
    response = requests.get("https://jsonplaceholder.typicode.com/users/999", timeout=10)

    assert response.status_code == 404