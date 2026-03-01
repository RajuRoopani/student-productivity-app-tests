"""
Pytest configuration for the Student Productivity App test suite.

Fixtures
--------
reset_storage (autouse) — wipes all in-memory state before *and* after each test
                          so tests are fully isolated.
client                  — synchronous FastAPI TestClient (uses ASGI transport).
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from student_app.main import app
from student_app.storage import storage


@pytest.fixture(autouse=True)
def reset_storage():
    """Wipe storage before and after every test for full isolation."""
    storage.reset()
    yield
    storage.reset()


@pytest.fixture
def client() -> TestClient:
    """Return a synchronous TestClient bound to the FastAPI app."""
    return TestClient(app)


# ---------------------------------------------------------------------------
# Convenience helper fixtures (available to all test modules)
# ---------------------------------------------------------------------------


@pytest.fixture
def user(client: TestClient) -> dict:
    """Create and return a default test user."""
    res = client.post("/users", json={
        "username": "testuser",
        "display_name": "Test User",
        "email": "testuser@example.com",
    })
    assert res.status_code == 201
    return res.json()


@pytest.fixture
def subject(client: TestClient, user: dict) -> dict:
    """Create and return a default subject for the test user."""
    res = client.post(f"/users/testuser/subjects", json={
        "name": "Mathematics",
        "teacher": "Prof. Smith",
        "color": "#4A90E2",
    })
    assert res.status_code == 201
    return res.json()


@pytest.fixture
def task(client: TestClient, user: dict) -> dict:
    """Create and return a default task for the test user."""
    res = client.post("/users/testuser/tasks", json={
        "title": "Complete homework",
        "description": "Finish chapter 5 exercises",
        "priority": "high",
        "category": "study",
        "tags": ["homework", "math"],
    })
    assert res.status_code == 201
    return res.json()
