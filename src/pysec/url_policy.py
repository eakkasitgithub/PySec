"""A deliberately small URL allowlist helper for the SSRF lesson."""

from urllib.parse import urlsplit


def validate_outbound_url(value: str, allowed_hosts: set[str]) -> str:
    """Accept only HTTPS URLs whose hostname exactly matches an allowlist entry.

    This is one layer of SSRF defense, not a complete solution. Production code
    must also constrain DNS resolution, redirects, resolved IP ranges, and network
    egress; see lessons/08_ssrf_defense/lesson.md.
    """
    parsed = urlsplit(value)
    if parsed.scheme.lower() != "https":
        raise ValueError("only HTTPS URLs are allowed")
    if parsed.username is not None or parsed.password is not None:
        raise ValueError("userinfo is not allowed in outbound URLs")
    if not parsed.hostname:
        raise ValueError("URL must include a hostname")
    if parsed.port not in (None, 443):
        raise ValueError("only the default HTTPS port is allowed")

    host = parsed.hostname.rstrip(".").lower()
    normalized_allowlist = {entry.rstrip(".").lower() for entry in allowed_hosts}
    if host not in normalized_allowlist:
        raise ValueError("hostname is not on the outbound allowlist")
    return value
