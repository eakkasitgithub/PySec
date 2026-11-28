from pysec.tenancy import Item, Principal, can_read_item

principal = Principal(subject="user-1", tenant_id="tenant-a", role="reader")
own = Item(item_id="one", tenant_id="tenant-a", value="visible")
other = Item(item_id="two", tenant_id="tenant-b", value="must stay private")
print(can_read_item(principal, own))
print(can_read_item(principal, other))
