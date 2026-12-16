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

def test_catalogue_id_get(client):
    response = client.get(f'{BASE_URL}/catalogue/123')
    assert response.status_code == 200
    assert response.json()['id'] == '123'

def test_cart_get(client):
    response = client.get(f'{BASE_URL}/carts/123')
    assert response.status_code == 200
    assert response.json()['id'] == '123'

def test_cart_post(client):
    response = client.post(f'{BASE_URL}/carts')
    assert response.status_code == 201
    assert response.json()['id'] == '123'

def test_cart_items_get(client):
    response = client.get(f'{BASE_URL}/carts/123/items')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_cart_items_post(client):
    response = client.post(f'{BASE_URL}/carts/123/items')
    assert response.status_code == 201
    assert response.json()['id'] == '123'

def test_order_get(client):
    response = client.get(f'{BASE_URL}/orders')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_order_post(client):
    response = client.post(f'{BASE_URL}/orders')
    assert response.status_code == 201
    assert response.json()['id'] == '123'

def test_customer_get(client):
    response = client.get(f'{BASE_URL}/customers/123')
    assert response.status_code == 200
    assert response.json()['id'] == '123'

def test_customer_post(client):
    response = client.post(f'{BASE_URL}/customers')
    assert response.status_code == 201
    assert response.json()['id'] == '123'
