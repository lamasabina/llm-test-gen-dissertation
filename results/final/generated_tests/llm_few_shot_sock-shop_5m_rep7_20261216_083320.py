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
def test_api_endpoints_with_id(path, id):
    response = requests.get(f"{BASE_URL}{path.format(id=id)}")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

@pytest.mark.parametrize("path, payload", [("/carts", {"id": "test-002", "name": "Test User"}), ("/orders", {"id": "test-002", "name": "Test User"})])
def test_api_endpoints_with_json_body(path, payload):
    response = requests.post(f"{BASE_URL}{path}", json=payload)
    assert response.status_code in (201, 400, 409)
    if response.status_code == 201:
        assert "id" in response.json()

@pytest.mark.parametrize("path, id", [("/carts/{id}/items", "test-001"), ("/orders/{id}", "test-001")])
def test_api_endpoints_with_id_and_json_body(path, id):
    payload = {"id": "test-002", "name": "Test User"}
    response = requests.post(f"{BASE_URL}{path.format(id=id)}", json=payload)
    assert response.status_code in (201, 400, 409)
    if response.status_code == 201:
        assert "id" in response.json()

@pytest.mark.parametrize("path, id", [("/carts/{id}", "test-001"), ("/orders/{id}", "test-001")])
def test_api_endpoints_with_id(path, id):
    response = requests.get(f"{BASE_URL}{path.format(id=id)}")
    assert response.status_code in (200, 404)
    if response.status_code == 200:
        assert "id" in response.json()

@pytest.mark.parametrize("path", ["/catalogue", "/catalogue/{id}", "/carts/{id}", "/carts", "/carts/{id}/items", "/orders", "/orders/{id}", "/customers/{id}", "/customers"])
def test_api_endpoints_with_no_id(path):
    response = requests.get(f"{BASE_URL}{path}")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "name" in data[0]
