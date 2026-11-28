from pysec.tokens import create_access_token, decode_access_token

secret = "local-demo-secret-which-is-at-least-32-bytes"
token = create_access_token(
    subject="user-01", tenant_id="tenant-a", role="reader", secret=secret
)
print(decode_access_token(token, secret))
