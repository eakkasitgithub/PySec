"""Short-lived JWT examples with an explicit algorithm and required claims."""

from datetime import datetime, timedelta, timezone

import jwt

ALGORITHM = "HS256"
ISSUER = "pysec-learning-lab"
AUDIENCE = "pysec-api"


def create_access_token(
    *,
    subject: str,
    tenant_id: str,
    role: str,
    secret: str,
    lifetime_minutes: int = 10,
) -> str:
    """Create a short-lived demo token. The secret must come from a secret store."""
    if len(secret.encode("utf-8")) < 32:
        raise ValueError("demo signing secret must be at least 32 bytes")
    if lifetime_minutes < 1 or lifetime_minutes > 60:
        raise ValueError("lifetime_minutes must be between 1 and 60")

    now = datetime.now(timezone.utc)
    claims = {
        "sub": subject,
        "tenant_id": tenant_id,
        "role": role,
        "iss": ISSUER,
        "aud": AUDIENCE,
        "iat": now,
        "exp": now + timedelta(minutes=lifetime_minutes),
    }
    return jwt.encode(claims, secret, algorithm=ALGORITHM)


def decode_access_token(token: str, secret: str) -> dict[str, object]:
    """Validate signature, fixed algorithm, issuer, audience, expiry, and claims."""
    if len(secret.encode("utf-8")) < 32:
        raise ValueError("demo signing secret must be at least 32 bytes")
    payload = jwt.decode(
        token,
        secret,
        algorithms=[ALGORITHM],
        issuer=ISSUER,
        audience=AUDIENCE,
        options={"require": ["sub", "tenant_id", "role", "iat", "exp", "iss", "aud"]},
    )
    return payload
