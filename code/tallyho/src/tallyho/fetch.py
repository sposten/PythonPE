"""Download a log over HTTP(S)."""

import logging

from tallyho import __version__

log = logging.getLogger(__name__)


class FetchError(Exception):
    """The download failed in a way the user should hear about."""


def is_url(source: str) -> bool:
    return source.startswith(("http://", "https://"))


def fetch_text(url: str, timeout: float = 10.0) -> str:
    """GET a URL and return its body as text. Raise FetchError on failure."""
    import requests  # imported here: it costs ~0.1 s, and most runs never need it

    headers = {"User-Agent": f"tallyho/{__version__} (+https://example.com/tallyho)"}
    log.info("fetching %s", url)
    try:
        resp = requests.get(url, headers=headers, timeout=timeout)
        resp.raise_for_status()
    except requests.RequestException as e:
        raise FetchError(f"could not fetch {url}: {e}") from e
    # requests defaults text/* without a charset to ISO-8859-1 (RFC 2616); prefer UTF-8
    if "charset" not in resp.headers.get("content-type", "").lower():
        resp.encoding = "utf-8"
    return resp.text
