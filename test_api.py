import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def check_user(data):
    assert isinstance(data, dict)
    assert type(data["id"]) is int
    for field in ("name", "username", "email"):
        assert isinstance(data[field], str)


def test_get_user():
    response = requests.get(f"{BASE_URL}/users/1", timeout=20)
    assert response.status_code == 200
    data = response.json()
    check_user(data)
    assert data["id"] == 1
    assert data["name"] == "Leanne Graham"
    assert data["username"] == "Bret"
    assert data["email"] == "Sincere@april.biz"


def test_create_user():
    user = {"name": "Anna Ivanova", "username": "anna", "email": "anna@example.com"}
    response = requests.post(f"{BASE_URL}/users", json=user, timeout=20)
    assert response.status_code == 201
    data = response.json()
    check_user(data)
    assert data["id"] == 11
    for field, value in user.items():
        assert data[field] == value


def test_update_user():
    user = {"name": "Anna Petrova", "username": "anna_new", "email": "anna.new@example.com"}
    response = requests.put(f"{BASE_URL}/users/1", json=user, timeout=20)
    assert response.status_code == 200
    data = response.json()
    check_user(data)
    assert data["id"] == 1
    for field, value in user.items():
        assert data[field] == value
