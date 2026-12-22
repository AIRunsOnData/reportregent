"""Command line entry point. Commands (connect, learn, check, run, why, correct) come later."""

from __future__ import annotations

import argparse

from reportregent import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="reportregent",
        description="Automated reporting for your data warehouse, with CI/CD built in.",
    )
    parser.add_argument("--version", action="version", version=f"reportregent {__version__}")
    parser.parse_args(argv)
    print(f"reportregent {__version__}: early preview, not released yet.")
    print("Follow progress: https://github.com/AIRunsOnData/reportregent")
    return 0
