import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = "http://localhost:80"

@pytest.mark.parametrize("endpoint", ["/catalogue", "/catalogue/{id}", "/carts/{id}", "/carts", "/carts/{id}/items", "/orders", "/orders/{id}", "/customers/{id}", "/customers"])
def test_api_endpoints(endpoint):
    response = requests.get(f"{BASE_URL}{endpoint}")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]

@pytest.mark.parametrize("endpoint, id", [("/catalogue/{id}", "test-001"), ("/carts/{id}", "test-001"), ("/carts/{id}/items", "test-001"), ("/orders/{id}", "test-001"), ("/customers/{id}", "test-001")])
def test_api_endpoints_with_path_parameters(endpoint, id):
    response = requests.get(f"{BASE_URL}{endpoint.format(id=id)}")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

@pytest.mark.parametrize("endpoint", ["/carts", "/carts/{id}/items"])
def test_api_endpoints_with_post_requests(endpoint):
    payload = {"id": "test-002", "name": "Test User"}
    response = requests.post(f"{BASE_URL}{endpoint.format(id=payload["id"])}", json=payload)
    assert response.status_code in (201, 400, 409)
    if response.status_code == 201:
        assert "id" in response.json()

@pytest.mark.parametrize("endpoint", ["/orders"])
def test_api_endpoints_with_get_requests(endpoint):
    response = requests.get(f"{BASE_URL}{endpoint}")
    assert response.status_code in (200, 401)
    if response.status_code == 200:
        assert "id" in response.json()

@pytest.mark.parametrize("endpoint", ["/customers"])
def test_api_endpoints_with_post_requests(endpoint):
    payload = {"id": "test-002", "name": "Test User"}
    response = requests.post(f"{BASE_URL}{endpoint}", json=payload)
    assert response.status_code in (201, 400, 409)
    if response.status_code == 201:
        assert "id" in response.json()
