import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = "http://localhost:80"

@pytest.mark.parametrize("path", ["/catalogue", "/catalogue/{id}", "/carts/{id}", "/carts", "/carts/{id}/items", "/orders", "/orders/{id}", "/customers/{id}", "/customers"])
def test_api_endpoints(path):
    response = requests.get(f"{BASE_URL}{path}")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]

@pytest.mark.parametrize("path, id", [("/catalogue/{id}", "test-001"), ("/carts/{id}", "test-001"), ("/carts/{id}/items", "test-001"), ("/orders/{id}", "test-001"), ("/customers/{id}", "test-001")])
def test_api_endpoints_with_path_parameters(path, id):
    response = requests.get(f"{BASE_URL}{path.format(id=id)}")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

@pytest.mark.parametrize("path", ["/carts", "/carts/{id}", "/carts/{id}/items", "/orders", "/orders/{id}", "/customers/{id}", "/customers"])
def test_api_endpoints_with_post(path):
    response = requests.post(f"{BASE_URL}{path}")
    assert response.status_code in (201, 400, 409)
    if response.status_code == 201:
        assert "id" in response.json()
