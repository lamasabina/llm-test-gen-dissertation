import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = 'http://localhost:80'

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
    if endpoint.startswith("/catalogue"):
        assert response.json()["products"]
    elif endpoint.startswith("/carts"):
        assert response.json()["cart"]
    elif endpoint.startswith("/orders"):
        assert response.json()["orders"]
    elif endpoint.startswith("/customers"):
        assert response.json()["customers"]
