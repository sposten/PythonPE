"""Requests and server errors per hour from the sample log, with pandas.

  uv run --no-project --with pandas --with matplotlib python code/hours_pandas.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw to files, not a window
import matplotlib.pyplot as plt
import pandas as pd

LOG = Path(__file__).parent / "data" / "access.log"
PATTERN = r'\[(?P<when>[^\]]+)\] "(?P<method>\S+) (?P<path>\S+) [^"]*" (?P<status>\d{3}) (?P<size>\d+)'

lines = pd.Series(LOG.read_text(encoding="utf-8").splitlines())
df = lines.str.extract(PATTERN).dropna()  # one column per named group; junk lines dropped
df["when"] = pd.to_datetime(df["when"], format="%d/%b/%Y:%H:%M:%S %z")
df["status"] = df["status"].astype(int)
df["size"] = df["size"].astype(int)

print(df.dtypes, "\n")
print(df["status"].value_counts().sort_index(), "\n")

hourly = df.groupby(df["when"].dt.hour).agg(
    requests=("status", "size"),
    errors=("status", lambda s: (s >= 500).sum()),
)
print(hourly.loc[13:17])

fig, ax = plt.subplots(figsize=(6.5, 3.2))
ax.bar(hourly.index, hourly["requests"], color="#2563eb", label="all requests")
ax.bar(hourly.index, hourly["errors"], color="#dc2626", label="5xx errors")
ax.set_xlabel("hour of day (UTC)")
ax.set_ylabel("requests")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(Path(__file__).parent / "hours.png", dpi=120)
print("saved hours.png")
