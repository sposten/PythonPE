"""The same hourly table with polars.

  uv run --no-project --with polars python code/hours_polars.py
"""

from pathlib import Path

import polars as pl

LOG = Path(__file__).parent / "data" / "access.log"
PATTERN = r'\[([^\]]+)\] "\S+ (\S+) [^"]*" (\d{3}) (\d+)'

df = (
    pl.DataFrame({"line": LOG.read_text(encoding="utf-8").splitlines()})
    .select(
        pl.col("line").str.extract(PATTERN, 1).str.to_datetime("%d/%b/%Y:%H:%M:%S %z").alias("when"),
        pl.col("line").str.extract(PATTERN, 2).alias("path"),
        pl.col("line").str.extract(PATTERN, 3).cast(pl.Int64).alias("status"),
    )
    .drop_nulls()
)
hourly = (
    df.group_by(pl.col("when").dt.hour().alias("hour"))
    .agg(pl.len().alias("requests"), (pl.col("status") >= 500).sum().alias("errors"))
    .sort("hour")
)
print(hourly.filter(pl.col("hour").is_between(13, 17)))
