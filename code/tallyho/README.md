# tallyho

Summarize web-server access logs (Combined Log Format): request counts, status codes, top paths, top clients, and when server errors peaked. The running example from Part 4 of *The "Pro Enough" Guide to Python*.

```bash
uv run tallyho ../data/access.log            # text report
uv run tallyho ../data/access.log --json     # machine-readable
uv run tallyho https://example.com/access.log
cat access.log | uv run tallyho -            # standard input
uv tool install .                            # put `tallyho` on your PATH
```

Optional config in `./tallyho.toml` or `~/.config/tallyho/config.toml`:

```toml
[tallyho]
top = 5
ignore = ["/static/*", "/favicon.ico"]
cache = true
cache_path = "~/.cache/tallyho.sqlite3"
timeout = 10.0
```

Development: `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src tests`.
