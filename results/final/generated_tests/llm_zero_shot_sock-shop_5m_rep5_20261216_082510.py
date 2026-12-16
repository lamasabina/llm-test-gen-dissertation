import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = 'http://localhost:80'

@pytest.fixture
def client():
    return requests.Session()

def test_list_products(client):
    response = client.get(f'{BASE_URL}/catalogue')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_get_product(client):
    response = client.get(f'{BASE_URL}/catalogue/1')
    assert response.status_code == 200
    assert response.json()['id'] == 1

def test_get_cart(client):
    response = client.get(f'{BASE_URL}/carts/1')
    assert response.status_code == 200
    assert response.json()['id'] == 1

def test_create_cart(client):
    response = client.post(f'{BASE_URL}/carts')
    assert response.status_code == 201
    assert response.json()['id'] == 1

def test_list_cart_items(client):
    response = client.get(f'{BASE_URL}/carts/1/items')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_add_item_to_cart(client):
    response = client.post(f'{BASE_URL}/carts/1/items')
    assert response.status_code == 201
    assert response.json()['id'] == 1

def test_list_orders(client):
    response = client.get(f'{BASE_URL}/orders')
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_create_order(client):
    response = client.post(f'{BASE_URL}/orders')
    assert response.status_code == 201
    assert response.json()['id'] == 1

def test_get_customer(client):
    response = client.get(f'{BASE_URL}/customers/1')
    assert response.status_code == 200
    assert response.json()['id'] == 1

def test_create_customer(client):
    response = client.post(f'{BASE_URL}/customers')
    assert response.status_code == 201
    assert response.json()['id'] == 1
