"""Small FastAPI capstone demonstrating JWT auth and tenant isolation.

Run locally with:
    PYSEC_JWT_SECRET='a-random-secret-of-at-least-32-bytes' uvicorn pysec.api:app --reload

The in-memory dataset and shared-secret token flow are for learning only.
"""

import os
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, Field

from pysec.tenancy import Item, Principal, can_read_item
from pysec.tokens import decode_access_token

security = HTTPBearer(auto_error=False)

# Demo fixtures deliberately contain two tenants to make isolation testable.
_ITEMS = {
    "item-a1": Item(item_id="item-a1", tenant_id="tenant-a", value="alpha report"),
    "item-a2": Item(item_id="item-a2", tenant_id="tenant-a", value="alpha invoice"),
    "item-b1": Item(item_id="item-b1", tenant_id="tenant-b", value="bravo report"),
}


class CreateItem(BaseModel):
    value: str = Field(min_length=1, max_length=200)


def create_app(secret: str | None = None) -> FastAPI:
    signing_secret = secret or os.getenv("PYSEC_JWT_SECRET", "")
    application = FastAPI(title="PySec Training API", version="0.1.0")
    items = dict(_ITEMS)  # isolate in-memory state for each test/app instance

    def current_principal(
        credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(security)],
    ) -> Principal:
        if credentials is None or credentials.scheme.lower() != "bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Bearer token required",
                headers={"WWW-Authenticate": "Bearer"},
            )
        try:
            claims = decode_access_token(credentials.credentials, signing_secret)
            return Principal(
                subject=str(claims["sub"]),
                tenant_id=str(claims["tenant_id"]),
                role=str(claims["role"]),
            )
        except (jwt.InvalidTokenError, ValueError, KeyError, TypeError) as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid bearer token",
                headers={"WWW-Authenticate": "Bearer"},
            ) from exc

    @application.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @application.get("/items")
    def list_items(
        principal: Annotated[Principal, Depends(current_principal)],
    ) -> list[dict[str, str]]:
        return [
            {"item_id": item.item_id, "value": item.value}
            for item in items.values()
            if can_read_item(principal, item)
        ]

    @application.get("/items/{item_id}")
    def get_item(
        item_id: str,
        principal: Annotated[Principal, Depends(current_principal)],
    ) -> dict[str, str]:
        item = items.get(item_id)
        # Return the same response for missing and cross-tenant resources to reduce
        # resource-existence disclosure. A real API should define this consistently.
        if item is None or not can_read_item(principal, item):
            raise HTTPException(status_code=404, detail="Item not found")
        return {"item_id": item.item_id, "value": item.value}

    @application.post("/items", status_code=201)
    def create_item(
        body: CreateItem,
        principal: Annotated[Principal, Depends(current_principal)],
    ) -> dict[str, str]:
        if principal.role not in {"writer", "tenant_admin"}:
            raise HTTPException(status_code=403, detail="Insufficient role")
        # A real implementation would use a database-generated identifier and
        # enforce tenant_id with a database constraint or row-level security.
        item_id = f"{principal.tenant_id}-new-{len(items) + 1}"
        item = Item(item_id=item_id, tenant_id=principal.tenant_id, value=body.value)
        items[item_id] = item
        return {"item_id": item.item_id, "value": item.value}

    return application


app = create_app()
