"""Convert between integers and Roman numerals.

    $ python roman.py 1994
    MCMXCIV
    $ python roman.py mcmxciv
    1994

Standard numerals only cover 1 to 3999. There is no zero, and 4000 would
need a fourth M, which the standard form does not allow.
"""

from __future__ import annotations

import sys

MIN, MAX = 1, 3999

# Ordered largest first. The subtractive pairs (CM, CD, XC, XL, IX, IV) are
# listed as symbols in their own right, which is what lets a single greedy
# loop produce 4 as IV instead of IIII.
SYMBOLS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]
VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def to_roman(number: int) -> str:
    # bool is a subclass of int in Python, so True would otherwise come out as "I".
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError(f"expected an integer, got {type(number).__name__}")
    if not MIN <= number <= MAX:
        raise ValueError(f"{number} is outside {MIN} to {MAX}")

    parts = []
    for value, symbol in SYMBOLS:
        count, number = divmod(number, value)
        parts.append(symbol * count)
    return "".join(parts)


def from_roman(text: str) -> int:
    numeral = text.strip().upper()
    if not numeral:
        raise ValueError("empty numeral")

    unknown = set(numeral) - VALUES.keys()
    if unknown:
        raise ValueError(f"not a Roman numeral character: {', '.join(sorted(unknown))}")

    # Read right to left. A symbol smaller than the one after it is subtracted
    # (the I in IV), otherwise it is added.
    total = 0
    previous = 0
    for char in reversed(numeral):
        value = VALUES[char]
        total += -value if value < previous else value
        previous = max(previous, value)

    # The loop above happily reads malformed input: IIII gives 4, IC gives 99.
    # Rather than write a rule for every way a numeral can be wrong, convert
    # the result back and require an exact match. Each number has exactly one
    # standard spelling, so anything else is rejected.
    if not MIN <= total <= MAX or to_roman(total) != numeral:
        raise ValueError(f"{text.strip()!r} is not a standard Roman numeral")
    return total


def convert(token: str) -> str:
    """Work out which direction the user wants from what they typed."""
    token = token.strip()
    if token.lstrip("+-").isdigit():
        return to_roman(int(token))
    return str(from_roman(token))


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip(), file=sys.stderr)
        return 2

    status = 0
    for token in argv:
        try:
            print(convert(token))
        except (ValueError, TypeError) as error:
            print(f"error: {error}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
