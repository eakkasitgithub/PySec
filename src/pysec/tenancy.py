"""Tenant-boundary authorization primitives for the API lesson."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Principal:
    subject: str
    tenant_id: str
    role: str


@dataclass(frozen=True)
class Item:
    item_id: str
    tenant_id: str
    value: str


def can_read_item(principal: Principal, item: Item) -> bool:
    """A role does not bypass tenant isolation in this example."""
    return principal.tenant_id == item.tenant_id and principal.role in {
        "reader",
        "writer",
        "tenant_admin",
    }
