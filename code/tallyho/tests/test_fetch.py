"""Test the HTTP code against a real (local, throwaway) web server."""

import threading
from collections.abc import Iterator
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest

from tallyho.fetch import FetchError, fetch_text, is_url


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        pass  # keep test output clean


@pytest.fixture
def server(tmp_path: Path) -> Iterator[str]:
    """Serve tmp_path on a free localhost port for the length of one test."""
    (tmp_path / "access.log").write_text("hello log\n", encoding="utf-8")
    handler = partial(QuietHandler, directory=str(tmp_path))
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}"
    httpd.shutdown()
    httpd.server_close()


def test_fetches_text(server: str) -> None:
    assert fetch_text(f"{server}/access.log") == "hello log\n"


def test_404_becomes_fetch_error(server: str) -> None:
    with pytest.raises(FetchError, match="404"):
        fetch_text(f"{server}/missing.log")


@pytest.mark.parametrize(
    ("source", "expected"),
    [("https://example.com/a.log", True), ("http://x", True), ("access.log", False), ("-", False)],
)
def test_is_url(source: str, expected: bool) -> None:
    assert is_url(source) is expected
