import pytest

users_db = []  # представь, что это база данных


@pytest.fixture
def new_user():
    user = {"name": "test_user", "status": "active"}
    users_db.append(user)  # до теста: добавили пользователя в базу
    yield user  # отдали пользователя тесту и ждём за дверью
    users_db.remove(user)  # после теста: удалили пользователя из базы


def test_user_in_db(new_user):
    assert new_user in users_db


def test_db_is_empty_after():
    assert users_db == []