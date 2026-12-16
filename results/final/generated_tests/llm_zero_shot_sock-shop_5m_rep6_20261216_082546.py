import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = 'http://localhost:80'

@pytest.fixture
def client():
    return requests.Session()

def test_catalogue_get(client):
    response = client.get(f'{BASE_URL}/catalogue')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_catalogue_get_id(client):
    response = client.get(f'{BASE_URL}/catalogue/1')
    assert response.status_code == 200
    assert response.json()['id'] == 1

def test_carts_get(client):
    response = client.get(f'{BASE_URL}/carts')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_carts_get_id(client):
    response = client.get(f'{BASE_URL}/carts/1')
    assert response.status_code == 200
    assert response.json()['id'] == 1

def test_carts_post(client):
    response = client.post(f'{BASE_URL}/carts')
    assert response.status_code == 201
    assert response.json()['id'] == 1

def test_carts_items_get(client):
    response = client.get(f'{BASE_URL}/carts/1/items')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_carts_items_post(client):
    response = client.post(f'{BASE_URL}/carts/1/items')
    assert response.status_code == 201
    assert response.json()['id'] == 1

def test_orders_get(client):
    response = client.get(f'{BASE_URL}/orders')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_orders_post(client):
    response = client.post(f'{BASE_URL}/orders')
    assert response.status_code == 201
    assert response.json()['id'] == 1

def test_customers_get(client):
    response = client.get(f'{BASE_URL}/customers')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_customers_get_id(client):
    response = client.get(f'{BASE_URL}/customers/1')
    assert response.status_code == 200
    assert response.json()['id'] == 1

def test_customers_post(client):
    response = client.post(f'{BASE_URL}/customers')
    assert response.status_code == 201
    assert response.json()['id'] == 1
