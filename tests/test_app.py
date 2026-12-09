import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from app import app, activities  # noqa: E402

client = TestClient(app)


def test_get_activities():
    # Arrange
    # Act
    response = client.get("/activities")
    # Assert
    assert response.status_code == 200
    assert "Chess Club" in response.json()


def test_signup_for_activity():
    # Arrange
    email = "newstudent@mergington.edu"
    # Act
    response = client.post(f"/activities/Chess Club/signup?email={email}")
    # Assert
    assert response.status_code == 200
    assert email in activities["Chess Club"]["participants"]


def test_signup_duplicate_is_rejected():
    # Arrange
    email = "michael@mergington.edu"
    # Act
    response = client.post(f"/activities/Chess Club/signup?email={email}")
    # Assert
    assert response.status_code == 400


def test_signup_unknown_activity():
    # Arrange
    # Act
    response = client.post("/activities/Unknown/signup?email=a@mergington.edu")
    # Assert
    assert response.status_code == 404


def test_unregister_from_activity():
    # Arrange
    email = "daniel@mergington.edu"
    # Act
    response = client.delete(f"/activities/Chess Club/unregister?email={email}")
    # Assert
    assert response.status_code == 200
    assert email not in activities["Chess Club"]["participants"]
