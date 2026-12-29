"""HTTP helpers for tests that talk to their own loopback servers."""

from __future__ import annotations

from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def open_loopback(url: str | Request, *args, **kwargs):
    """Open only a request addressed to a local HTTP test server."""
    target = url.full_url if isinstance(url, Request) else str(url)
    parsed = urlsplit(target)
    if (parsed.scheme not in {"http", "https"}
            or parsed.hostname not in {"127.0.0.1", "::1", "localhost"}):
        raise ValueError("test HTTP helper only opens loopback URLs")
    # The URL above is restricted to a test-owned loopback server.
    return urlopen(url, *args, **kwargs)  # nosemgrep: python.lang.security.audit.dynamic-urllib-use-detected.dynamic-urllib-use-detected
