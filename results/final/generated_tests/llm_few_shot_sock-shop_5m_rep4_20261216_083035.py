import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = "http://localhost:80"

def test_catalogue_get():
    response = requests.get(f"{BASE_URL}/catalogue")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]

def test_catalogue_get_with_id():
    id = "test-001"
    response = requests.get(f"{BASE_URL}/catalogue/{id}")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

def test_carts_get():
    id = "test-001"
    response = requests.get(f"{BASE_URL}/carts/{id}")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

def test_carts_post():
    payload = {"id": "test-002", "name": "Test User"}
    response = requests.post(f"{BASE_URL}/carts", json=payload)
    assert response.status_code in (201, 400, 409)
    if response.status_code == 201:
        assert "id" in response.json()

def test_carts_items_get():
    id = "test-001"
    response = requests.get(f"{BASE_URL}/carts/{id}/items")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

def test_carts_items_post():
    id = "test-001"
    payload = {"id": "test-002", "name": "Test User"}
    response = requests.post(f"{BASE_URL}/carts/{id}/items", json=payload)
    assert response.status_code in (201, 400, 409)
    if response.status_code == 201:
        assert "id" in response.json()

def test_orders_get():
    response = requests.get(f"{BASE_URL}/orders")
    assert response.status_code in (200, 401)
    if response.status_code == 200:
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0

def test_orders_post():
    payload = {"id": "test-002", "name": "Test User"}
    response = requests.post(f"{BASE_URL}/orders", json=payload)
    assert response.status_code in (201, 401, 400)
    if response.status_code == 201:
        assert "id" in response.json()

def test_customers_get():
    id = "test-001"
    response = requests.get(f"{BASE_URL}/customers/{id}")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

def test_customers_post():
    payload = {"id": "test-002", "name": "Test User"}
    response = requests.post(f"{BASE_URL}/customers", json=payload)
    assert response.status_code in (201, 400)
    if response.status_code == 201:
        assert "id" in response.json()
