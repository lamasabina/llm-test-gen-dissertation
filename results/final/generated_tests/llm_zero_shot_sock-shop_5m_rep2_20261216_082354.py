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

    if endpoint == "/catalogue/{id}":
        assert response.json()["id"] == "123"
    elif endpoint == "/carts/{id}":
        assert response.json()["id"] == "123"
    elif endpoint == "/carts/{id}/items":
        assert response.json()["items"][0]["id"] == "123"
    elif endpoint == "/orders":
        assert response.json()["orders"][0]["id"] == "123"
    elif endpoint == "/customers/{id}":
        assert response.json()["id"] == "123"
    elif endpoint == "/customers":
        assert response.json()["customers"][0]["id"] == "123"
