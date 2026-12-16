"""Command line interface for the random password generator."""

from __future__ import annotations

import argparse
import sys

from password_generator import generate_password


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate strong random passwords using Python's secure random source."
    )
    parser.add_argument("-l", "--length", type=int, default=20, help="password length (default: 20)")
    parser.add_argument("-n", "--count", type=int, default=1, help="number of passwords to generate (default: 1)")
    parser.add_argument("--no-uppercase", action="store_false", dest="use_uppercase", help="omit A-Z")
    parser.add_argument("--no-lowercase", action="store_false", dest="use_lowercase", help="omit a-z")
    parser.add_argument("--no-digits", action="store_false", dest="use_digits", help="omit 0-9")
    parser.add_argument("--no-symbols", action="store_false", dest="use_symbols", help="omit punctuation")
    parser.add_argument(
        "--exclude-ambiguous",
        action="store_true",
        help="omit characters that are easy to confuse, such as I, l, 1, O, and 0",
    )
    parser.add_argument(
        "--allow-missing-categories",
        action="store_false",
        dest="require_each",
        help="do not require at least one character from every enabled category",
    )
    parser.set_defaults(use_uppercase=True, use_lowercase=True, use_digits=True, use_symbols=True, require_each=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.count < 1:
        parser.error("--count must be at least 1")

    try:
        passwords = [
            generate_password(
                args.length,
                use_uppercase=args.use_uppercase,
                use_lowercase=args.use_lowercase,
                use_digits=args.use_digits,
                use_symbols=args.use_symbols,
                exclude_ambiguous=args.exclude_ambiguous,
                require_each=args.require_each,
            )
            for _ in range(args.count)
        ]
    except ValueError as error:
        parser.error(str(error))

    for index, password in enumerate(passwords, start=1):
        if args.count > 1:
            print(f"{index}: {password}")
        else:
            print(password)
    return 0


if __name__ == "__main__":
    sys.exit(main())