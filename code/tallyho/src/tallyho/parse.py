"""Turn lines of a web-server access log into LogRecord objects."""

import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

# Combined Log Format, e.g.
# 192.0.2.7 - - [01/Dec/2026:09:14:02 +0000] "GET /about HTTP/1.1" 200 5120 "-" "curl/8.17.0"
LINE_RE = re.compile(
    r"(?P<ip>\S+) \S+ \S+ \[(?P<when>[^\]]+)\] "
    r'"(?P<method>[A-Z]+) (?P<path>\S+) [^"]*" '
    r"(?P<status>\d{3}) (?P<size>\d+|-)"
)
TIME_FORMAT = "%d/%b/%Y:%H:%M:%S %z"
MONTH_NAMES = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
MONTHS = {name: number for number, name in enumerate(MONTH_NAMES, start=1)}


@dataclass(frozen=True, slots=True)
class LogRecord:
    """One request from the log."""

    ip: str
    when: datetime
    method: str
    path: str
    status: int
    size: int


def parse_when(text: str) -> datetime:
    """Parse '01/Dec/2026:09:14:02 +0000' quickly; fall back to strptime if unusual.

    strptime is general and therefore slow; profiling showed it was most of
    tallyho's run time. Slicing a fixed-width string is several times faster.
    """
    try:
        if (
            len(text) != 26
            or text[2] != "/"
            or text[6] != "/"
            or text[11] != ":"
            or text[14] != ":"
            or text[17] != ":"
            or text[20] != " "
            or text[21] not in ("+", "-")
        ):
            raise ValueError("unexpected timestamp layout")
        sign = -1 if text[21] == "-" else 1
        offset = timedelta(hours=int(text[22:24]), minutes=int(text[24:26]))
        return datetime(
            int(text[7:11]), MONTHS[text[3:6]], int(text[0:2]),
            int(text[12:14]), int(text[15:17]), int(text[18:20]),
            tzinfo=timezone(sign * offset),
        )  # fmt: skip
    except (IndexError, KeyError, ValueError):
        return datetime.strptime(text, TIME_FORMAT)


def parse_line(line: str) -> LogRecord | None:
    """Parse one log line; return None if it isn't a log entry."""
    m = LINE_RE.match(line)
    if m is None:
        return None
    try:
        when = parse_when(m["when"])
    except ValueError:  # matched the shape, but the timestamp is nonsense
        return None
    size = m["size"]
    return LogRecord(
        ip=m["ip"],
        when=when,
        method=m["method"],
        path=m["path"],
        status=int(m["status"]),
        size=0 if size == "-" else int(size),
    )


def iter_records(lines: Iterable[str]) -> Iterator[LogRecord | None]:
    """Yield a LogRecord (or None for junk) for every line, lazily."""
    for line in lines:
        yield parse_line(line)
