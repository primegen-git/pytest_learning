import requests

ENDPOINT = "http://localhost:8000"


def test_hello_world():
    response = requests.get(ENDPOINT)
    assert response.status_code == 200
