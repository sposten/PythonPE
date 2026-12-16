from pathlib import Path

from tallyho.parse import iter_records
from tallyho.report import Summary, render_text, summarize


def load(path: Path, **kwargs: object) -> Summary:
    with path.open(encoding="utf-8") as f:
        return summarize(iter_records(f), **kwargs)  # type: ignore[arg-type]


def test_tiny_log(tiny_log: Path) -> None:
    s = load(tiny_log)
    assert s.requests == 2
    assert s.skipped == 1
    assert s.statuses == {200: 1, 500: 1}
    assert s.errors_by_hour == {15: 1}


def test_sample_log_totals(sample_log: Path) -> None:
    s = load(sample_log, top=3)
    assert s.requests == 2610
    assert s.skipped == 2
    assert s.statuses == {200: 2196, 304: 75, 401: 150, 404: 129, 500: 60}
    assert s.top_ips[0] == ("203.0.113.66", 150)
    assert len(s.top_paths) == 3


def test_ignore_patterns(sample_log: Path) -> None:
    s = load(sample_log, ignore=["/static/*", "/favicon.ico"])
    assert all(not p.startswith("/static/") for p, _ in s.top_paths)
    assert s.requests < 2610


def test_round_trip_through_dict(sample_log: Path) -> None:
    s = load(sample_log)
    assert Summary.from_dict(s.to_dict()) == s


def test_render_mentions_the_outage(sample_log: Path) -> None:
    text = render_text(load(sample_log))
    assert "peaked at 15:00 UTC" in text
def test_errors_by_hour_normalizes_to_utc() -> None:
    line = '192.0.2.7 - - [01/Dec/2026:10:00:00 -0500] "GET /boom HTTP/1.1" 500 0 "-" "test"'
    s = summarize(iter_records([line]))
    assert s.errors_by_hour == {15: 1}
    assert "peaked at 15:00 UTC" in render_text(s)
