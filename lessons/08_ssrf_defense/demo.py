from pysec.url_policy import validate_outbound_url

allowed = {"api.example.test"}
print(validate_outbound_url("https://api.example.test/v1", allowed))
try:
    validate_outbound_url("https://attacker.example/", allowed)
except ValueError as error:
    print(f"Blocked destination: {error}")
