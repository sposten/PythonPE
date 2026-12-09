# PythonPE — The "Pro Enough" Guide to Python

A friendly, practical, zero-gatekeeping guide to Python for students and young engineers: install it properly with uv, learn the language and its traps, use the tools working engineers use (ruff, a type checker, pytest), and grow a 25-line script into a tested, typed, installable command-line tool.

## Files in This Repository

- **[`pro-enough-python-guide.md`](pro-enough-python-guide.md)** — Full Markdown source (figures, Mermaid diagrams, exercises).
- **[`pro-enough-python-guide.html`](pro-enough-python-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-python-guide.pdf`](pro-enough-python-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.
- **[`code/`](code/)** — Everything the guide runs:
  - `tallyho/` — the running project: a log-analysis CLI package with 34 tests, clean under ruff and mypy `--strict`.
  - `stage1/tally.py` — tallyho's first, 25-line version.
  - `make_sample_logs.py` and `data/access.log` — the fake (documentation-IP-only) access log used throughout.
  - `bench_concurrency.py`, `bench_numpy.py`, `hours_pandas.py`, `hours_polars.py` — the benchmarks and data examples from Parts 3 and 5.

## What's Inside

1. **Part 1: Getting Set Up** — Why Python (and the 90-second history), where it fits next to Bash, JavaScript, C and Rust, installing it properly in 2026 (python.org, Windows install manager, Homebrew, uv), what's new through Python 3.15, virtual environments, pip and uv, the REPL, editors and Jupyter.
2. **Part 2: The Language** — Names and objects, types, strings and f-strings, bytes and encodings, lists/tuples/dicts/sets, comprehensions and `match`, functions and the mutable-default trap, modules and the import system, exceptions done well, files and paths with CSV/JSON/TOML, classes and dataclasses, iterators, generators, context managers and decorators.
3. **Part 3: The Professional Toolbelt** — Type hints with mypy, Pyright or ty, ruff for lint and format, pytest (fixtures, parametrize, coverage), a standard-library tour (argparse, logging, subprocess, datetime/zoneinfo, itertools, collections, functools, sqlite3, re), HTTP with requests and httpx, concurrency honestly (threads, processes, asyncio, the GIL and the free-threaded build), and performance (timeit, cProfile, Tachyon, NumPy).
4. **Part 4: Build "tallyho"** — A running project: from a quick script to a src-layout package with argparse, tests, strict types, lint, a TOML config, logging, profiling-driven speedups, a SQLite cache, an HTTP fetch, a `--json` mode, a wheel and `uv tool install`, plus publishing to PyPI in outline.
5. **Part 5: Python in the Real World** — Data work with NumPy, pandas, polars and matplotlib; automation recipes (safe renaming, polite and legal scraping, scheduling); security basics (eval, pickle, secrets, typosquatting, auditing); Git, CI and containers.
6. **Part 6: When Things Break** — The "My Python is broken, now what?" playbook, debugging with `breakpoint()` and pdb, and where to go next.
7. **Appendix A:** Cheat sheet (uv, syntax, files and data, quality tools, quick checks).
8. **Appendix B:** A–Z glossary.
9. **Appendix C:** Where to learn more (books, docs, sites, YouTube, communities, practice).
10. **Appendix D:** Answers to every Try It Yourself exercise.

## Try the Code

```bash
cd code/tallyho
uv run pytest                          # 34 tests
uv run ruff check . && uv run mypy src tests
uv run tallyho ../data/access.log

cd ../..
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
```

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-python-guide.md
```

Writes the `.html` and `.pdf` next to the Markdown (diagrams rendered by Mermaid at build time).

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-python-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
