from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_custom_exception_a_response():
    response = client.get("/check-condition", params={"value": 3})

    assert response.status_code == 400
    assert response.json() == {
        "error": "condition_failed",
        "message": "value должен быть не меньше 10",
        "status_code": 400,
    }


def test_custom_exception_b_response():
    response = client.get("/custom-resource/999")

    assert response.status_code == 404
    assert response.json() == {
        "error": "resource_not_found",
        "message": "Ресурс 999 не найден",
        "status_code": 404,
    }


def test_validation_error_response():
    response = client.post(
        "/validate-user",
        json={
            "username": "vasya",
            "age": 17,
            "email": "not-email",
            "password": "123",
        },
    )

    body = response.json()

    assert response.status_code == 422
    assert body["error"] == "validation_error"
    assert body["status_code"] == 422
    assert {item["field"] for item in body["details"]} == {"age", "email", "password"}
