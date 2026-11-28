from fastapi.testclient import TestClient

from pysec.api import create_app
from pysec.tokens import create_access_token

SECRET = "api-test-secret-with-at-least-32-bytes"


def token(tenant_id: str, role: str = "reader") -> str:
    return create_access_token(
        subject="test-user", tenant_id=tenant_id, role=role, secret=SECRET
    )


def test_health_is_public() -> None:
    client = TestClient(create_app(SECRET))
    assert client.get("/health").json() == {"status": "ok"}


def test_items_are_scoped_to_authenticated_tenant() -> None:
    client = TestClient(create_app(SECRET))
    response = client.get("/items", headers={"Authorization": f"Bearer {token('tenant-a')}"})
    assert response.status_code == 200
    assert {item["item_id"] for item in response.json()} == {"item-a1", "item-a2"}


def test_cross_tenant_item_lookup_returns_404() -> None:
    client = TestClient(create_app(SECRET))
    response = client.get(
        "/items/item-b1",
        headers={"Authorization": f"Bearer {token('tenant-a')}"},
    )
    assert response.status_code == 404


def test_missing_token_returns_401() -> None:
    client = TestClient(create_app(SECRET))
    assert client.get("/items").status_code == 401


def test_reader_cannot_create_item() -> None:
    client = TestClient(create_app(SECRET))
    response = client.post(
        "/items",
        headers={"Authorization": f"Bearer {token('tenant-a', 'reader')}"},
        json={"value": "new record"},
    )
    assert response.status_code == 403


def test_writer_can_create_item() -> None:
    client = TestClient(create_app(SECRET))
    response = client.post(
        "/items",
        headers={"Authorization": f"Bearer {token('tenant-a', 'writer')}"},
        json={"value": "new record"},
    )
    assert response.status_code == 201
    assert response.json()["value"] == "new record"
