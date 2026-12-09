#!/usr/bin/env python3
"""Generate the fake web-server access log used throughout the guide.

Run from the repo root:  python3 code/make_sample_logs.py
Writes code/data/access.log (one day, Combined Log Format, fixed seed).
Every IP address is from the documentation ranges (RFC 5737), so none is real.
"""

import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent / "data" / "access.log"
rng = random.Random(2026)

IPS = [f"192.0.2.{n}" for n in range(1, 40)] + [f"198.51.100.{n}" for n in range(1, 25)]
BOT = "203.0.113.66"  # one noisy client that hammers the login page
PATHS = [
    ("/", 30), ("/index.html", 12), ("/about", 6), ("/blog/", 10),
    ("/blog/hello-world", 8), ("/blog/python-tips", 7), ("/static/site.css", 14),
    ("/static/app.js", 14), ("/favicon.ico", 9), ("/api/items", 6), ("/login", 4),
]
AGENTS = [
    "Mozilla/5.0 (X11; Linux x86_64) Firefox/145.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 15_6) Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/143.0",
    "curl/8.17.0",
]


def line(ts: datetime, ip: str, method: str, path: str, status: int, size: int, agent: str) -> str:
    stamp = ts.strftime("%d/%b/%Y:%H:%M:%S +0000")
    return f'{ip} - - [{stamp}] "{method} {path} HTTP/1.1" {status} {size} "-" "{agent}"'


def main() -> None:
    start = datetime(2026, 12, 1, tzinfo=timezone.utc)
    paths, weights = zip(*PATHS)
    rows = []
    for _ in range(2400):
        # busier in the daytime: pick an hour from a lumpy distribution
        hour = min(23, max(0, int(rng.gauss(14, 4.5))))
        ts = start + timedelta(hours=hour, seconds=rng.randrange(3600))
        path = rng.choices(paths, weights)[0]
        status = 200
        r = rng.random()
        if r < 0.06:
            status, path = 404, rng.choice(["/wp-admin", "/old-page", "/blog/typo", "/.env"])
        elif r < 0.09:
            status = 304
        size = 0 if status == 304 else rng.randrange(300, 48_000)
        rows.append((ts, rng.choice(IPS), "GET", path, status, size, rng.choice(AGENTS)))
    # a 20-minute outage at 15:40 with 500s on the API
    for _ in range(60):
        ts = start + timedelta(hours=15, minutes=40 + rng.randrange(20), seconds=rng.randrange(60))
        rows.append((ts, rng.choice(IPS), "GET", "/api/items", 500, 0, rng.choice(AGENTS)))
    # the noisy bot trying passwords
    for _ in range(150):
        ts = start + timedelta(hours=3, seconds=rng.randrange(1800))
        rows.append((ts, BOT, "POST", "/login", 401, 120, "python-requests/2.34.2"))
    rows.sort(key=lambda r: r[0])
    text = [line(*r) for r in rows]
    # real logs have junk in them; so does ours
    text.insert(500, "this line is not a log entry")
    text.insert(1700, "")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(text) + "\n", encoding="utf-8")
    print(f"wrote {len(text)} lines to {OUT}")


if __name__ == "__main__":
    main()
