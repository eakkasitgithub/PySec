from fastapi.testclient import TestClient

from pysec.api import create_app
from pysec.tokens import create_access_token

secret = "local-demo-secret-which-is-at-least-32-bytes"
app = create_app(secret)
token = create_access_token(
    subject="user-01", tenant_id="tenant-a", role="reader", secret=secret
)
client = TestClient(app)
response = client.get("/items", headers={"Authorization": f"Bearer {token}"})
print(response.status_code, response.json())
