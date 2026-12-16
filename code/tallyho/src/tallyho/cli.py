"""The tallyho command line."""

import argparse
import json
import logging
import sys
from collections.abc import Sequence
from pathlib import Path

from tallyho import __version__
from tallyho.cache import Cache, make_key
from tallyho.config import Config, ConfigError, find_config, load_config
from tallyho.fetch import FetchError, fetch_text, is_url
from tallyho.parse import iter_records
from tallyho.report import Summary, render_text, summarize

log = logging.getLogger("tallyho")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="tallyho",
        description="Summarize web-server access logs: status codes, top paths, top clients.",
    )
    p.add_argument("sources", nargs="+", help="log file, URL, or - for standard input")
    p.add_argument("-n", "--top", type=int, help="how many top paths/clients to show")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    p.add_argument("--no-cache", action="store_true", help="don't read or write the cache")
    p.add_argument("--config", type=Path, help="path to a tallyho.toml file")
    p.add_argument("-v", "--verbose", action="count", default=0, help="-v for info, -vv for debug")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def read_source(source: str, cfg: Config) -> str:
    if source == "-":
        return sys.stdin.read()
    if is_url(source):
        return fetch_text(source, timeout=cfg.timeout)
    return Path(source).read_text(encoding="utf-8", errors="replace")


def analyze(source: str, cfg: Config, top: int, use_cache: bool) -> Summary:
    text = read_source(source, cfg)
    settings = {"top": top, "ignore": list(cfg.ignore)}
    if not use_cache:
        return summarize(iter_records(text.splitlines()), top=top, ignore=cfg.ignore)
    key = make_key(text, settings)
    with Cache(cfg.cache_path) as cache:
        if (hit := cache.get(key)) is not None:
            return Summary.from_dict(hit)
        summary = summarize(iter_records(text.splitlines()), top=top, ignore=cfg.ignore)
        cache.put(key, source, summary.to_dict())
        return summary


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    level = [logging.WARNING, logging.INFO, logging.DEBUG][min(args.verbose, 2)]
    logging.basicConfig(level=level, format="%(levelname)s %(name)s: %(message)s")
    try:
        cfg = load_config(find_config(args.config))
    except ConfigError as e:
        log.error("%s", e)
        return 2
    if args.top is not None:
        if args.top < 1:
            log.error("--top must be a whole number >= 1, got %r", args.top)
            return 2
        top = args.top
    else:
        top = cfg.top
    use_cache = cfg.cache and not args.no_cache
    results: dict[str, Summary] = {}
    status = 0
    for source in args.sources:
        try:
            results[source] = analyze(source, cfg, top, use_cache)
        except (OSError, FetchError) as e:
            log.error("%s", e)
            status = 1
    if not results:
        return status
    if args.json:
        print(json.dumps({s: r.to_dict() for s, r in results.items()}, indent=2))
    else:
        print("\n\n".join(render_text(r, title=s) for s, r in results.items()))
    return status
