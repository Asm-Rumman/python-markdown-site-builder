"""Command line interface: python -m mdsite build CONTENT OUTPUT --title "My Site"."""

import argparse
import sys
from pathlib import Path
from typing import List, Optional

from . import __version__
from .builder import build_site


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="mdsite", description="Build a static site from Markdown files.")
    parser.add_argument("--version", action="version", version="mdsite " + __version__)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="render a content folder into HTML")
    build.add_argument("content", type=Path, help="folder with .md files")
    build.add_argument("output", type=Path, help="folder to write HTML into")
    build.add_argument("--title", default="My Site", help="site title shown on every page")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = make_parser().parse_args(argv)
    try:
        written = build_site(args.content, args.output, args.title)
    except (FileNotFoundError, ValueError) as error:
        print("Error: %s" % error, file=sys.stderr)
        return 1
    for path in written:
        print("wrote", path)
    print("Done: %d page(s)." % len(written))
    return 0


if __name__ == "__main__":
    sys.exit(main())
