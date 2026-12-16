import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = 'http://localhost:80'

@pytest.mark.parametrize('endpoint', ['/catalogue', '/catalogue/{id}', '/carts/{id}', '/carts', '/carts/{id}/items', '/orders', '/orders/{id}', '/customers/{id}', '/customers'])
def test_endpoints(endpoint):
    response = requests.get(BASE_URL + endpoint)
    assert response.status_code == 200

@pytest.mark.parametrize('endpoint', ['/catalogue', '/catalogue/{id}', '/carts/{id}', '/carts', '/carts/{id}/items', '/orders', '/orders/{id}', '/customers/{id}', '/customers'])
def test_json_response(endpoint):
    response = requests.get(BASE_URL + endpoint)
    assert response.json()

@pytest.mark.parametrize('endpoint', ['/catalogue', '/catalogue/{id}', '/carts/{id}', '/carts', '/carts/{id}/items', '/orders', '/orders/{id}', '/customers/{id}', '/customers'])
def test_http_status_code(endpoint):
    response = requests.get(BASE_URL + endpoint)
    assert response.status_code == 200

@pytest.mark.parametrize('endpoint', ['/catalogue', '/catalogue/{id}', '/carts/{id}', '/carts', '/carts/{id}/items', '/orders', '/orders/{id}', '/customers/{id}', '/customers'])
def test_at_least_one_field_in_json_response(endpoint):
    response = requests.get(BASE_URL + endpoint)
    assert response.json()
