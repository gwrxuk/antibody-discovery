#!/usr/bin/env python3
"""
CLI script for antibody discovery and analysis.
"""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Antibody discovery CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze antibody chain")
    analyze_parser.add_argument("sequence", help="Amino acid sequence")
    analyze_parser.add_argument(
        "--chain",
        choices=["H", "L"],
        default="H",
        help="Chain type (default: H)",
    )
    analyze_parser.add_argument(
        "--scheme",
        default="imgt",
        choices=["imgt", "chothia", "kabat", "aho"],
        help="Numbering scheme (default: imgt)",
    )

    # Extract CDRs command
    extract_parser = subparsers.add_parser("extract-cdrs", help="Extract CDRs from H+L pair")
    extract_parser.add_argument("heavy", help="Heavy chain sequence")
    extract_parser.add_argument("light", help="Light chain sequence")
    extract_parser.add_argument(
        "--scheme",
        default="imgt",
        choices=["imgt", "chothia", "kabat", "aho"],
        help="Numbering scheme (default: imgt)",
    )

    # Humanize command
    humanize_parser = subparsers.add_parser("humanize", help="Humanize antibody chain")
    humanize_parser.add_argument("sequence", help="Sequence to humanize")
    humanize_parser.add_argument(
        "--chain",
        choices=["H", "L"],
        default="H",
        help="Chain type (default: H)",
    )
    humanize_parser.add_argument(
        "--scheme",
        default="imgt",
        choices=["imgt", "chothia", "kabat", "aho"],
        help="Numbering scheme (default: imgt)",
    )

    args = parser.parse_args()

    if args.command == "analyze":
        from antibody_discovery.discovery import analyze_antibody

        result = analyze_antibody(args.sequence, args.chain, args.scheme)
        out = {
            "valid": result.valid,
            "chain_type": result.chain_type,
            "cdr1": result.cdr1_seq,
            "cdr2": result.cdr2_seq,
            "cdr3": result.cdr3_seq,
        }
        print(json.dumps(out, indent=2))

    elif args.command == "extract-cdrs":
        from antibody_discovery.discovery import extract_cdrs

        result = extract_cdrs(args.heavy, args.light, args.scheme)
        print(json.dumps(result, indent=2))

    elif args.command == "humanize":
        from antibody_discovery.optimization import humanize_chain

        result = humanize_chain(args.sequence, args.chain, args.scheme)
        if result:
            print(result)
        else:
            print("Humanization failed", file=__import__("sys").stderr)
            raise SystemExit(1)


if __name__ == "__main__":
    main()
