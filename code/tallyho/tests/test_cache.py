from pathlib import Path

import pytest

import tallyho.cache
from tallyho.cache import Cache, make_key


def test_put_then_get(tmp_path: Path) -> None:
    key = make_key("some log text", {"top": 5})
    with Cache(tmp_path / "c.sqlite3") as cache:
        assert cache.get(key) is None
        cache.put(key, "test", {"requests": 1})
        assert cache.get(key) == {"requests": 1}


def test_settings_change_the_key() -> None:
    assert make_key("x", {"top": 5}) != make_key("x", {"top": 6})


def test_format_version_changes_the_key(monkeypatch: pytest.MonkeyPatch) -> None:
    before = make_key("x", {})
    monkeypatch.setattr(tallyho.cache, "CACHE_FORMAT", 999)
    assert make_key("x", {}) != before
