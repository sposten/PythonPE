"""Shared pytest fixtures."""

from pathlib import Path

import pytest

GOOD = '192.0.2.7 - - [01/Dec/2026:09:14:02 +0000] "GET /about HTTP/1.1" 200 5120 "-" "curl/8.17.0"'


@pytest.fixture
def sample_log() -> Path:
    """The guide's full sample log (2,612 lines)."""
    return Path(__file__).parent / "sample.log"


@pytest.fixture
def tiny_log(tmp_path: Path) -> Path:
    """A three-line log in a throwaway directory."""
    p = tmp_path / "tiny.log"
    p.write_text(
        GOOD
        + "\n"
        + GOOD.replace("200 5120", "500 0").replace("09:14", "15:41")
        + "\n"
        + "garbage\n",
        encoding="utf-8",
    )
    return p


@pytest.fixture
def no_user_config(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Run in an empty directory with HOME pointed at it, so no real config or cache is used."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("HOME", str(tmp_path))
    return tmp_path
