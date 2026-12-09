"""tally.py: count status codes and top pages in a web-server access log."""

import sys
from collections import Counter

statuses = Counter()
pages = Counter()
skipped = 0

with open(sys.argv[1], encoding="utf-8") as log:
    for line in log:
        parts = line.split('"')
        if len(parts) < 3:
            skipped += 1
            continue
        method, path, _proto = parts[1].split()
        status = parts[2].split()[0]
        statuses[status] += 1
        pages[path] += 1

print("Status codes:", dict(sorted(statuses.items())))
print("Top pages:")
for path, count in pages.most_common(5):
    print(f"  {count:5d}  {path}")
print(f"Skipped {skipped} line(s) that didn't look like log entries")
