from datetime import UTC, datetime

import pytest

from tallyho.parse import TIME_FORMAT, LogRecord, iter_records, parse_line, parse_when

from .conftest import GOOD


def test_parses_a_good_line() -> None:
    rec = parse_line(GOOD)
    assert rec == LogRecord(
        ip="192.0.2.7",
        when=datetime(2026, 12, 1, 9, 14, 2, tzinfo=UTC),
        method="GET",
        path="/about",
        status=200,
        size=5120,
    )


@pytest.mark.parametrize(
    "line",
    [
        "",
        "garbage",
        '192.0.2.7 - - [not a date] "GET / HTTP/1.1" 200 1',
        '192.0.2.7 - - [01/Dec/2026:09:14:02 +0000] "GET / HTTP/1.1" OK 1',
        '192.0.2.7 - - [01/Dec/2026:09:14:02 X0000] "GET / HTTP/1.1" 200 1',
        '192.0.2.7 - - [01/Dec/2026:09:14:02 +0000extra] "GET / HTTP/1.1" 200 1',
    ],
)
def test_rejects_junk(line: str) -> None:
    assert parse_line(line) is None


def test_dash_size_means_zero() -> None:
    rec = parse_line(GOOD.replace("5120", "-"))
    assert rec is not None and rec.size == 0


def test_iter_records_is_lazy() -> None:
    gen = iter_records(iter([GOOD, "junk"]))
    assert next(gen) is not None
    assert next(gen) is None


@pytest.mark.parametrize(
    "text",
    ["01/Dec/2026:09:14:02 +0000", "31/Jan/2027:23:59:59 -0500", "07/Mar/2026:00:00:00 +0530"],
)
def test_fast_timestamp_matches_strptime(text: str) -> None:
    assert parse_when(text) == datetime.strptime(text, TIME_FORMAT)
