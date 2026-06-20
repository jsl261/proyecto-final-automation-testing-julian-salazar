import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_user():
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200
    assert "id" in response.json()

def test_create_user():
    payload = {"name": "Julian", "job": "QA Automation"}
    response = requests.post(f"{BASE_URL}/users", json=payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Julian"

def test_delete_user():
    response = requests.delete(f"{BASE_URL}/users/1")
    assert response.status_code == 200 # JSONPlaceholder retorna 200 al borrar

def test_chaining_create_and_get():
    payload = {"name": "Morpheus", "job": "Leader"}
    create_resp = requests.post(f"{BASE_URL}/users", json=payload)
    user_id = create_resp.json().get("id")
    assert user_id is not None