"""Summarize LogRecords and render the summary as text or JSON-ready data."""

from collections import Counter
from collections.abc import Iterable
from dataclasses import asdict, dataclass, field
from datetime import UTC
from fnmatch import fnmatch
from typing import Any

from tallyho.parse import LogRecord


@dataclass(slots=True)
class Summary:
    """Everything tallyho reports about one log."""

    requests: int = 0
    skipped: int = 0
    bytes_sent: int = 0
    statuses: dict[int, int] = field(default_factory=dict)
    top_paths: list[tuple[str, int]] = field(default_factory=list)
    top_ips: list[tuple[str, int]] = field(default_factory=list)
    errors_by_hour: dict[int, int] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Return plain data that json.dumps can handle."""
        data = asdict(self)
        data["statuses"] = {str(k): v for k, v in sorted(self.statuses.items())}
        data["errors_by_hour"] = {str(k): v for k, v in sorted(self.errors_by_hour.items())}
        data["top_paths"] = [{"path": p, "count": n} for p, n in self.top_paths]
        data["top_ips"] = [{"ip": ip, "count": n} for ip, n in self.top_ips]
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Summary":
        """Rebuild a Summary from to_dict() output (used by the cache)."""
        return cls(
            requests=data["requests"],
            skipped=data["skipped"],
            bytes_sent=data["bytes_sent"],
            statuses={int(k): v for k, v in data["statuses"].items()},
            top_paths=[(d["path"], d["count"]) for d in data["top_paths"]],
            top_ips=[(d["ip"], d["count"]) for d in data["top_ips"]],
            errors_by_hour={int(k): v for k, v in data["errors_by_hour"].items()},
        )


def summarize(
    records: Iterable[LogRecord | None],
    top: int = 5,
    ignore: Iterable[str] = (),
) -> Summary:
    """Tally records into a Summary. None entries count as skipped lines."""
    patterns = list(ignore)
    statuses: Counter[int] = Counter()
    paths: Counter[str] = Counter()
    ips: Counter[str] = Counter()
    errors: Counter[int] = Counter()
    summary = Summary()
    for rec in records:
        if rec is None:
            summary.skipped += 1
            continue
        if any(fnmatch(rec.path, pat) for pat in patterns):
            continue
        summary.requests += 1
        summary.bytes_sent += rec.size
        statuses[rec.status] += 1
        paths[rec.path] += 1
        ips[rec.ip] += 1
        if rec.status >= 500:
            errors[rec.when.astimezone(UTC).hour] += 1
    summary.statuses = dict(sorted(statuses.items()))
    summary.top_paths = paths.most_common(top)
    summary.top_ips = ips.most_common(top)
    summary.errors_by_hour = dict(sorted(errors.items()))
    return summary


def render_text(summary: Summary, title: str = "") -> str:
    """Render a Summary as a small human-readable report."""
    lines = []
    if title:
        lines.append(f"== {title} ==")
    lines.append(
        f"{summary.requests:,} requests, {summary.bytes_sent / 1e6:.1f} MB sent, "
        f"{summary.skipped} line(s) skipped"
    )
    codes = "  ".join(f"{code}: {n}" for code, n in summary.statuses.items())
    lines.append(f"Status codes  {codes}")
    lines.append("Top paths")
    lines += [f"  {n:6,}  {path}" for path, n in summary.top_paths]
    lines.append("Top clients")
    lines += [f"  {n:6,}  {ip}" for ip, n in summary.top_ips]
    if summary.errors_by_hour:
        worst = max(summary.errors_by_hour, key=lambda h: summary.errors_by_hour[h])
        lines.append(
            f"Server errors (5xx) peaked at {worst:02d}:00 UTC with {summary.errors_by_hour[worst]}"
        )
    return "\n".join(lines)
