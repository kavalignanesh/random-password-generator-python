"""Secure random password generation helpers."""

from __future__ import annotations

import secrets
import string


AMBIGUOUS_CHARACTERS = frozenset("Il1|O0o")


def generate_password(
    length: int = 20,
    *,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    exclude_ambiguous: bool = False,
    require_each: bool = True,
) -> str:
    """Generate a password using Python's operating-system-backed randomness.

    When ``require_each`` is true, the result includes at least one character
    from every enabled category. The requested length must leave room for them.
    """
    if isinstance(length, bool) or not isinstance(length, int) or length < 1:
        raise ValueError("length must be a positive integer")

    categories = []
    if use_uppercase:
        categories.append(string.ascii_uppercase)
    if use_lowercase:
        categories.append(string.ascii_lowercase)
    if use_digits:
        categories.append(string.digits)
    if use_symbols:
        categories.append(string.punctuation)

    if exclude_ambiguous:
        categories = [
            "".join(character for character in category if character not in AMBIGUOUS_CHARACTERS)
            for category in categories
        ]

    categories = [category for category in categories if category]
    if not categories:
        raise ValueError("enable at least one non-empty character category")
    if require_each and length < len(categories):
        raise ValueError(
            f"length must be at least {len(categories)} to include every enabled category"
        )

    alphabet = "".join(categories)
    # Rejection sampling keeps every valid password equally likely.
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if not require_each or all(any(char in category for char in password) for category in categories):
            return password
