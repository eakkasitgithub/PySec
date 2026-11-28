from pysec.tenancy import Item, Principal, can_read_item


def test_same_tenant_reader_can_read_item() -> None:
    assert can_read_item(
        Principal(subject="u1", tenant_id="tenant-a", role="reader"),
        Item(item_id="i1", tenant_id="tenant-a", value="secret"),
    )


def test_cross_tenant_access_is_denied_even_for_tenant_admin() -> None:
    assert not can_read_item(
        Principal(subject="admin", tenant_id="tenant-a", role="tenant_admin"),
        Item(item_id="i2", tenant_id="tenant-b", value="other tenant data"),
    )


def test_unknown_role_is_denied() -> None:
    assert not can_read_item(
        Principal(subject="u1", tenant_id="tenant-a", role="guest"),
        Item(item_id="i1", tenant_id="tenant-a", value="secret"),
    )
