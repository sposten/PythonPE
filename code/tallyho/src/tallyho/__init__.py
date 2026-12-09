"""tallyho: summarize web-server access logs."""

__version__ = "0.1.0"


def main() -> None:
    """Console-script entry point (see [project.scripts] in pyproject.toml)."""
    from tallyho.cli import main as cli_main

    raise SystemExit(cli_main())
