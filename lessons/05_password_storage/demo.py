from pysec.passwords import hash_password, verify_password

encoded = hash_password("local-demo-password")
print(f"Stored hash: {encoded}")
print(f"Correct password: {verify_password('local-demo-password', encoded)}")
print(f"Wrong password: {verify_password('incorrect', encoded)}")
