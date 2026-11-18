import os
import tempfile

import pytest

os.environ["DB_PATH"] = os.path.join(tempfile.mkdtemp(), "test.db")

from app import app  # noqa: E402


@pytest.fixture
def client():
    return app.test_client()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json() == {"status": "ok"}


def test_add_and_list(client):
    assert client.post("/items", json={"name": "widget"}).status_code == 201
    names = [i["name"] for i in client.get("/items").get_json()]
    assert "widget" in names
