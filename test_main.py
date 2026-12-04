
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Student Management API"
    }


def test_get_students():
    response = client.get("/students")

    assert response.status_code == 200
    assert len(response.json()) >= 2


def test_add_student():
    response = client.post(
        "/students",
        json={
            "name": "Harshini",
            "course": "Python"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Harshini"


def test_get_student():
    response = client.get("/students/1")

    assert response.status_code == 200
    assert response.json()["name"] == "Rahul"


def test_student_not_found():
    response = client.get("/students/999")

    assert response.status_code == 404
