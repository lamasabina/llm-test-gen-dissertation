import requests
import pytest

BASE_URL = 'http://localhost:80'

BASE_URL = 'http://localhost:80'

@pytest.mark.parametrize('endpoint, method, status_code, response_body', [
    ('/catalogue', 'GET', 200, {'products': [{'id': 1, 'name': 'Product 1'}, {'id': 2, 'name': 'Product 2'}]}),
    ('/catalogue/{id}', 'GET', 200, {'product': {'id': 1, 'name': 'Product 1'}}),
    ('/catalogue/{id}', 'GET', 404, {'message': 'Not found'}),
    ('/carts/{id}', 'GET', 200, {'cart': {'id': 1, 'items': [{'id': 1, 'name': 'Item 1'}]}}),
    ('/carts/{id}', 'GET', 404, {'message': 'Not found'}),
    ('/carts', 'POST', 201, {'cart': {'id': 1}}),
    ('/carts/{id}/items', 'GET', 200, {'items': [{'id': 1, 'name': 'Item 1'}]}),
    ('/carts/{id}/items', 'GET', 404, {'message': 'Not found'}),
    ('/carts/{id}/items', 'POST', 201, {'item': {'id': 1, 'name': 'Item 1'}}),
    ('/orders', 'GET', 200, {'orders': [{'id': 1, 'customer_id': 1}]}),
    ('/orders', 'GET', 401, {'message': 'Unauthorized'}),
    ('/orders', 'POST', 201, {'order': {'id': 1, 'customer_id': 1}}),
    ('/orders', 'POST', 401, {'message': 'Unauthorized'}),
    ('/customers/{id}', 'GET', 200, {'customer': {'id': 1, 'name': 'Customer 1'}}),
    ('/customers/{id}', 'GET', 404, {'message': 'Not found'}),
    ('/customers', 'POST', 201, {'customer': {'id': 1, 'name': 'Customer 1'}}),
    ('/customers', 'POST', 400, {'message': 'Bad request'})
])
def test_endpoints(endpoint, method, status_code, response_body):
    url = BASE_URL + endpoint
    headers = {'Content-Type': 'application/json'}
    response = requests.request(method, url, headers=headers)
    assert response.status_code == status_code
    if response_body:
        assert response.json() == response_body
