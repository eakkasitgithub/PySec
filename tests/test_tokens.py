from datetime import datetime, timedelta, timezone

import jwt
import pytest

from pysec.tokens import ALGORITHM, AUDIENCE, ISSUER, create_access_token, decode_access_token

SECRET = "local-test-secret-with-at-least-32-bytes"


def test_issue_and_validate_access_token() -> None:
    token = create_access_token(
        subject="user-1", tenant_id="tenant-a", role="reader", secret=SECRET
    )
    claims = decode_access_token(token, SECRET)
    assert claims["sub"] == "user-1"
    assert claims["tenant_id"] == "tenant-a"
    assert claims["role"] == "reader"


def test_reject_wrong_secret() -> None:
    token = create_access_token(
        subject="user-1", tenant_id="tenant-a", role="reader", secret=SECRET
    )
    with pytest.raises(jwt.InvalidTokenError):
        decode_access_token(token, "another-secret-with-at-least-32-bytes")


def test_reject_expired_token() -> None:
    now = datetime.now(timezone.utc)
    token = jwt.encode(
        {
            "sub": "user-1",
            "tenant_id": "tenant-a",
            "role": "reader",
            "iss": ISSUER,
            "aud": AUDIENCE,
            "iat": now - timedelta(minutes=10),
            "exp": now - timedelta(minutes=1),
        },
        SECRET,
        algorithm=ALGORITHM,
    )
    with pytest.raises(jwt.ExpiredSignatureError):
        decode_access_token(token, SECRET)


def test_reject_short_secret() -> None:
    with pytest.raises(ValueError, match="32 bytes"):
        create_access_token(
            subject="user-1", tenant_id="tenant-a", role="reader", secret="too-short"
        )
