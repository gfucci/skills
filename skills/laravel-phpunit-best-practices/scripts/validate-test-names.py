#!/usr/bin/env python3
"""Validate explicitly selected PHPUnit test method names without changing files."""

import argparse
import re
import sys


MAX_NAME_LENGTH = 50
CAMEL_CASE = re.compile(r"[a-z][A-Za-z0-9]*")


def validate_name(name):
    errors = []

    if CAMEL_CASE.fullmatch(name) is None:
        errors.append(
            f"NAME ERROR: {name!r} must use camelCase: start with a lowercase "
            "ASCII letter and contain only ASCII letters and digits."
        )

    if len(name) > MAX_NAME_LENGTH:
        errors.append(
            f"LENGTH ERROR: {name!r} has {len(name)} characters; "
            f"the maximum is {MAX_NAME_LENGTH}."
        )

    return errors


def main():
    parser = argparse.ArgumentParser(
        description=(
            "Validate PHPUnit test method names: camelCase and "
            f"at most {MAX_NAME_LENGTH} characters."
        )
    )
    parser.add_argument(
        "--name",
        action="append",
        required=True,
        help="Exact test method name; repeat for each touched method.",
    )
    args = parser.parse_args()

    errors = [error for name in args.name for error in validate_name(name)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print(f"SUCCESS: {len(args.name)} test method name(s) passed static checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
