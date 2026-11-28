import pytest

from pysec.url_policy import validate_outbound_url

ALLOWED = {"api.example.test", "llm-provider.example.test"}


def test_accepts_allowlisted_https_url() -> None:
    url = "https://api.example.test/v1/models"
    assert validate_outbound_url(url, ALLOWED) == url


@pytest.mark.parametrize(
    "url",
    [
        "http://api.example.test/",
        "https://attacker.example/",
        "https://api.example.test.evil.invalid/",
        "https://user:pass@api.example.test/",
        "https://api.example.test:8443/",
    ],
)
def test_rejects_disallowed_outbound_urls(url: str) -> None:
    with pytest.raises(ValueError):
        validate_outbound_url(url, ALLOWED)
