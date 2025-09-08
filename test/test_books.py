import pytest
from fastapi.testclient import TestClient
from app.main import app, books

client = TestClient(app)


def test_setup_function():
    """reset the books dictionary before running any test"""
    books.clear()


# # this run automatically before each method call in this test file
# @pytest.fixture(autouse=True)
# def clear_books():
#     books.clear()


def test_hello_world():
    payload = {"message": "hello, world"}

    get_resp = client.get("/")

    assert get_resp.status_code == 200
    assert get_resp.json() == payload


def test_add_book_and_get_books():
    payload = {"id": 101, "author": "prem chand", "title": "do baill"}

    # send post request

    post_resp = client.post("/books", json=payload)

    # check status coode return on successful add
    assert post_resp.status_code == 201
    assert post_resp.json() == payload

    # get request
    get_resp = client.get("/books")

    # check if book is added or not
    assert get_resp.status_code == 200
    assert get_resp.json() == {"101": {"author": "prem chand", "title": "do baill"}}


def test_cannot_add_duplicate_books():
    payload = {"id": 102, "author": "GN Berman", "title": "Mathematical Analysis"}

    # first post
    client.post("/books", json=payload)

    # second post should give error
    post_resp = client.post("/books", json=payload)

    assert post_resp.status_code == 409  # conflict status code
    assert post_resp.json() == {"detail": "book already exists"}


def test_update_existing_book():
    payload = {
        "id": 102,
        "author": "GN Berman",
        "title": "Mathematical Analysis updated",
    }

    # update existing book -> put request
    put_resp = client.put("/books", json=payload)

    assert put_resp.status_code == 200
    assert put_resp.json() == payload


def test_updating_non_existing_book():
    payload = {
        "id": 103,
        "author": "author does not exist",
        "title": "book is fake",
    }

    # updating request for non-existing book
    put_resp = client.put("/books", json=payload)

    assert put_resp.status_code == 404


def test_partial_update_for_existing_book():
    payload = {"id": 101, "title": "do baill updated"}

    # partial updated on book id = 101
    patch_resp = client.patch("/books", json=payload)

    assert patch_resp.status_code == 200
    assert patch_resp.json() == {
        "id": 101,
        "author": "prem chand",
        "title": "do baill updated",
    }

    ## checking with author now
    payload = {"id": 101, "author": "prem chand updated"}

    patch_resp = client.patch("/books", json=payload)

    assert patch_resp.status_code == 200
    assert patch_resp.json() == {
        "id": 101,
        "author": "prem chand updated",
        "title": "do baill updated",
    }


def test_partial_update_for_non_existing_book():
    payload = {"id": 104, "title": "do baill updated"}

    # partial updated on book id = 101
    patch_resp = client.patch("/books", json=payload)

    assert patch_resp.status_code == 404


def test_delete_books():
    payload = {"id": 101}

    # send delete request
    delete_resp = client.delete("/books", params=payload)

    assert delete_resp.status_code == 200


def test_delete_for_non_existing_book():
    payload = {"id": 110}

    # send delete request
    delete_resp = client.delete("/books", params=payload)

    assert delete_resp.status_code == 404


# parameterize testing
"""
 idea is very simple for each item in the list mentioned as
 a args for the parametrize test method, the below mentioned method
 run.
"""


@pytest.mark.parametrize(
    "book_id, author, title",
    [
        (1, "author 1", "title 1"),
        (2, "author 2", "title 2"),
        (3, "author 3", "title 3"),
    ],
)
def test_multiple_book_add(book_id, author, title):
    payload = {"id": book_id, "author": author, "title": title}

    post_resp = client.post("/books", json=payload)

    assert post_resp.status_code == 201

    assert post_resp.json() == payload
