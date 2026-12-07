"""Unit and integration tests for the GET /students/{roll_no} endpoint."""

import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_get_student_by_numeric_roll_no_returns_200() -> None:
    response = client.get("/students/101")

    assert response.status_code == 200
    assert response.json() == {
        "roll_no": "101",
        "name": "Ananya Verma",
        "course": "B.Tech",
        "department": "Computer Science & Engineering",
        "year": 1,
        "semester": 2,
        "email": "ananya.verma@university.edu",
    }


def test_get_student_by_alphanumeric_roll_no_returns_200() -> None:
    response = client.get("/students/CS2024001")

    assert response.status_code == 200
    payload = response.json()
    assert payload["roll_no"] == "CS2024001"
    assert payload["name"] == "Aarav Sharma"
    assert payload["course"] == "B.Tech"
    assert payload["department"] == "Computer Science & Engineering"
    assert payload["year"] == 2
    assert payload["semester"] == 4
    assert payload["email"] == "aarav.sharma@university.edu"


def test_get_student_lookup_is_case_insensitive() -> None:
    response = client.get("/students/cs2024001")

    assert response.status_code == 200
    assert response.json()["roll_no"] == "CS2024001"


def test_get_student_nonexistent_roll_no_returns_404() -> None:
    response = client.get("/students/99999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Student with roll number '99999' was not found."
    }


@pytest.mark.parametrize(
    "invalid_roll_no",
    [
        "invalid@123",
        "cs-2024",
        "123456789012345678901",
    ],
)
def test_get_student_invalid_roll_no_format_returns_422(invalid_roll_no: str) -> None:
    response = client.get(f"/students/{invalid_roll_no}")

    assert response.status_code == 422
