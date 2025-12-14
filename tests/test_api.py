import json
import pytest
from flask import Flask

from src.app import app as flask_app

@pytest.fixture()
def client():
    flask_app.config.update({"TESTING": True})
    return flask_app.test_client()


def test_crud_flow(client):
    # Create
    resp = client.post("/inventory", json={"name": "Milk", "price": 2.99, "stock": 10})
    assert resp.status_code == 201
    item = resp.get_json()
    item_id = item["id"]

    # Read all
    resp = client.get("/inventory")
    assert resp.status_code == 200
    assert any(i["id"] == item_id for i in resp.get_json())

    # Read one
    resp = client.get(f"/inventory/{item_id}")
    assert resp.status_code == 200

    # Update
    resp = client.patch(f"/inventory/{item_id}", json={"price": 3.49, "stock": 8})
    assert resp.status_code == 200
    updated = resp.get_json()
    assert updated["price"] == 3.49
    assert updated["stock"] == 8

    # Delete
    resp = client.delete(f"/inventory/{item_id}")
    assert resp.status_code == 200
    assert resp.get_json()["deleted"] is True


def test_invalid_create(client):
    resp = client.post("/inventory", json={"name": "Eggs"})
    assert resp.status_code == 400


def test_not_found(client):
    resp = client.get("/inventory/9999")
    assert resp.status_code == 404
