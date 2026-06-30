"""
Unit tests for the Sneaker API.

Key pattern: FastAPI's dependency_overrides lets us replace get_db with a
MagicMock, so these tests never touch a real database.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock

from main import app
from database import get_db


# ── Helpers ────────────────────────────────────────────────────────────────────

def make_mock_sneaker(**overrides):
    """Return a MagicMock that looks like a Sneaker ORM object."""
    defaults = {
        "id": 1,
        "name": "Air Max 90",
        "colorway": "White/Black",
        "price": 120.0,
        "size": 10.5,
    }
    sneaker = MagicMock()
    for key, value in {**defaults, **overrides}.items():
        setattr(sneaker, key, value)
    return sneaker


# ── Fixtures ───────────────────────────────────────────────────────────────────

@pytest.fixture
def mock_db():
    return MagicMock()


@pytest.fixture
def client(mock_db):
    # Swap out the real DB session with our mock for every test that uses this fixture
    app.dependency_overrides[get_db] = lambda: mock_db
    yield TestClient(app)
    app.dependency_overrides.clear()


# ── GET /sneakers ──────────────────────────────────────────────────────────────

def test_get_sneakers_returns_empty_list(client, mock_db):
    mock_db.query.return_value.all.return_value = []

    response = client.get("/sneakers")

    assert response.status_code == 200
    assert response.json() == []


def test_get_sneakers_returns_all_sneakers(client, mock_db):
    mock_db.query.return_value.all.return_value = [
        make_mock_sneaker(id=1, name="Air Max 90"),
        make_mock_sneaker(id=2, name="Jordan 1", price=180.0),
    ]

    response = client.get("/sneakers")
    data = response.json()

    assert response.status_code == 200
    assert len(data) == 2
    assert data[0]["name"] == "Air Max 90"
    assert data[1]["name"] == "Jordan 1"


# ── GET /sneakers/{id} ─────────────────────────────────────────────────────────

def test_get_sneaker_by_id_returns_sneaker(client, mock_db):
    mock_db.query.return_value.filter.return_value.first.return_value = make_mock_sneaker()

    response = client.get("/sneakers/1")
    data = response.json()

    assert response.status_code == 200
    assert data["name"] == "Air Max 90"
    assert data["price"] == 120.0


def test_get_sneaker_by_id_returns_404_when_not_found(client, mock_db):
    mock_db.query.return_value.filter.return_value.first.return_value = None

    response = client.get("/sneakers/999")

    assert response.status_code == 404


# ── POST /sneakers ─────────────────────────────────────────────────────────────

def test_create_sneaker_returns_201(client, mock_db):
    # Simulate the DB assigning an id after commit (via refresh)
    def assign_id(obj):
        obj.id = 1

    mock_db.refresh.side_effect = assign_id

    response = client.post("/sneakers", json={
        "name": "Jordan 1",
        "colorway": "Bred",
        "price": 180.0,
        "size": 11.0,
    })

    assert response.status_code == 201
    assert response.json()["name"] == "Jordan 1"
    assert response.json()["colorway"] == "Bred"


def test_create_sneaker_calls_db_correctly(client, mock_db):
    mock_db.refresh.side_effect = lambda obj: setattr(obj, "id", 1)

    client.post("/sneakers", json={
        "name": "Yeezy 350",
        "colorway": "Zebra",
        "price": 220.0,
        "size": 9.5,
    })

    mock_db.add.assert_called_once()
    mock_db.commit.assert_called_once()
    mock_db.refresh.assert_called_once()


def test_create_sneaker_missing_required_field_returns_422(client, mock_db):
    response = client.post("/sneakers", json={"name": "Air Force 1"})  # missing colorway, price, size

    assert response.status_code == 422


# ── Stub endpoints (Challenge 1) ───────────────────────────────────────────────

def test_update_sneaker_returns_501_until_implemented(client, mock_db):
    response = client.put("/sneakers/1", json={"price": 150.0})

    assert response.status_code == 501


def test_delete_sneaker_returns_501_until_implemented(client, mock_db):
    response = client.delete("/sneakers/1")

    assert response.status_code == 501
