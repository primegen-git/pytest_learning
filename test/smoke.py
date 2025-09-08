from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_return_hello_world():

    # act

    response = client.get("/")

    # assert
    assert response.status_code == 200
    assert response.json() == {"message": "hello, world"}
