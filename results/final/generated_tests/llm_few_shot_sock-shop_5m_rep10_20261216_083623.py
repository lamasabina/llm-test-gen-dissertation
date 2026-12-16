import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = "http://localhost:80"

@pytest.fixture
def client():
    return requests.Session()

def test_catalogue_get(client):
    response = client.get(f"{BASE_URL}/catalogue")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]

def test_catalogue_get_with_id(client):
    response = client.get(f"{BASE_URL}/catalogue/123")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "name" in data

def test_carts_get(client):
    response = client.get(f"{BASE_URL}/carts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "items" in data[0]

def test_carts_get_with_id(client):
    response = client.get(f"{BASE_URL}/carts/123")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "items" in data

def test_carts_post(client):
    response = client.post(f"{BASE_URL}/carts", json={"id": "123"})
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "items" in data

def test_carts_items_get(client):
    response = client.get(f"{BASE_URL}/carts/123/items")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]

def test_carts_items_get_with_id(client):
    response = client.get(f"{BASE_URL}/carts/123/items/123")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "name" in data

def test_carts_items_post(client):
    response = client.post(f"{BASE_URL}/carts/123/items", json={"id": "123", "name": "Test Item"})
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "name" in data

def test_orders_get(client):
    response = client.get(f"{BASE_URL}/orders")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "customer" in data[0]

def test_orders_get_with_id(client):
    response = client.get(f"{BASE_URL}/orders/123")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "customer" in data

def test_orders_post(client):
    response = client.post(f"{BASE_URL}/orders", json={"id": "123", "customer": "123"})
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "customer" in data

def test_customers_get(client):
    response = client.get(f"{BASE_URL}/customers")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]

def test_customers_get_with_id(client):
    response = client.get(f"{BASE_URL}/customers/123")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "name" in data

def test_customers_post(client):
    response = client.post(f"{BASE_URL}/customers", json={"id": "123", "name": "Test User"})
    assert response.status_code == 201
    data = response.json()
    assert isinstance(data, dict)
    assert "id" in data
    assert "name" in data
