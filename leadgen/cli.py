"""
CLI entry point for the lead generation system.

Usage:
    python -m leadgen <zip_or_location> [--categories cat1,cat2,...] [--output FILE]
"""

import argparse
import json
import sys

from .discovery import discover_leads
from .qualification import qualify_leads
from .formatter import format_all_leads
from .config import DEFAULT_CATEGORIES


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="leadgen",
        description=(
            "Modern Inflection LLC — Local business lead generation for "
            "custom fridge magnet sales."
        ),
    )
    parser.add_argument(
        "location",
        help="ZIP code or 'City, State' to search around.",
    )
    parser.add_argument(
        "--categories",
        type=lambda s: [c.strip() for c in s.split(",")],
        default=None,
        help=(
            "Comma-separated business categories to search. "
            "Defaults to all 12 standard categories."
        ),
    )
    parser.add_argument(
        "--output",
        "-o",
        default=None,
        help="Write output to a file instead of stdout.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="json_output",
        help="Output raw lead data as JSON (for integrations).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    print(f"Discovering leads near {args.location}...", file=sys.stderr)
    leads = discover_leads(args.location, args.categories)
    print(f"Found {len(leads)} businesses. Qualifying...", file=sys.stderr)

    qualified = qualify_leads(leads)

    if args.json_output:
        output = json.dumps([l.to_dict() for l in qualified], indent=2)
    else:
        output = format_all_leads(qualified)

    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Results written to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
