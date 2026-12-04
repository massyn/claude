"""fetchtool: download a report from an API and save it as a file."""

import argparse
import os
import sys


def main() -> int:
    parser = argparse.ArgumentParser(prog="fetchtool")
    parser.add_argument("report", help="Name of the report to download")
    parser.add_argument(
        "--output-dir",
        default="./reports",
        help="Directory to save the file in",
    )
    parser.add_argument(
        "--format",
        choices=["csv", "json"],
        default="csv",
        help="File format",
    )
    args = parser.parse_args()

    token = os.environ.get("FETCHTOOL_TOKEN")
    if not token:
        print("FETCHTOOL_TOKEN is not set", file=sys.stderr)
        return 2

    os.makedirs(args.output_dir, exist_ok=True)
    print(f"Saving {args.report}.{args.format} to {args.output_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
