from pysec.passwords import hash_password, verify_password


def test_password_hash_verifies_and_is_not_plaintext() -> None:
    password = "correct horse battery staple"
    encoded = hash_password(password)
    assert encoded != password
    assert encoded.startswith("$argon2id$")
    assert verify_password(password, encoded)
    assert not verify_password("wrong password", encoded)


def test_malformed_hash_returns_false() -> None:
    assert not verify_password("password", "not-an-argon2-hash")
