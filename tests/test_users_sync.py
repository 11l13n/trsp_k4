from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_get_and_delete_user_sync():
    created = client.post("/users", json={"username": "petya", "age": 21})

    assert created.status_code == 201
    created_body = created.json()
    assert created_body["id"] >= 1
    assert created_body["username"] == "petya"
    assert created_body["age"] == 21

    fetched = client.get(f"/users/{created_body['id']}")
    assert fetched.status_code == 200
    assert fetched.json() == created_body

    deleted = client.delete(f"/users/{created_body['id']}")
    assert deleted.status_code == 204
    assert deleted.content == b""


def test_get_missing_user_sync():
    response = client.get("/users/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"
