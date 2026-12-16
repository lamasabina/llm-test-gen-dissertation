import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = 'http://localhost:80'

@pytest.mark.parametrize('endpoint, method', [
    ('/catalogue', 'GET'),
    ('/catalogue/{id}', 'GET'),
    ('/carts/{id}', 'GET'),
    ('/carts', 'POST'),
    ('/carts/{id}/items', 'GET'),
    ('/carts/{id}/items', 'POST'),
    ('/orders', 'GET'),
    ('/orders', 'POST'),
    ('/customers/{id}', 'GET'),
    ('/customers', 'POST')
])
def test_endpoints(endpoint, method):
    url = BASE_URL + endpoint
    response = requests.request(method, url)
    assert response.status_code == 200
    if method == 'GET':
        assert response.json()['data']
