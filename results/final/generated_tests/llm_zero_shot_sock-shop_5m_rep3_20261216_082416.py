import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = "http://localhost:80"

@pytest.mark.parametrize("endpoint", [
    "/catalogue",
    "/catalogue/{id}",
    "/carts/{id}",
    "/carts",
    "/carts/{id}/items",
    "/orders",
    "/customers/{id}",
    "/customers"
])
def test_endpoints(endpoint):
    response = requests.get(f"{BASE_URL}{endpoint}")
    assert response.status_code == 200

@pytest.mark.parametrize("endpoint, id", [
    ("/catalogue/{id}", "123"),
    ("/carts/{id}", "123"),
    ("/carts/{id}/items", "123"),
    ("/orders", "123"),
    ("/customers/{id}", "123"),
    ("/customers", "123")
])
def test_endpoints_with_id(endpoint, id):
    response = requests.get(f"{BASE_URL}{endpoint.format(id=id)}")
    assert response.status_code == 200
    assert response.json()["id"] == id

@pytest.mark.parametrize("endpoint", [
    "/catalogue",
    "/carts",
    "/orders",
    "/customers"
])
def test_endpoints_post(endpoint):
    response = requests.post(f"{BASE_URL}{endpoint}")
    assert response.status_code == 201

@pytest.mark.parametrize("endpoint, id", [
    ("/carts/{id}/items", "123"),
    ("/orders", "123"),
    ("/customers/{id}", "123")
])
def test_endpoints_post_with_id(endpoint, id):
    response = requests.post(f"{BASE_URL}{endpoint.format(id=id)}")
    assert response.status_code == 201
    assert response.json()["id"] == id
