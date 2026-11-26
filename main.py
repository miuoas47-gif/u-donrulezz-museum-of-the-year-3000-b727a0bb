# SPDX-License-Identifier: MIT
"""Museum of the Year 3000 — a one-line exhibit.

Run with no arguments: prints exactly one original funny line
about the Museum of the Year 3000, then exits 0. Deterministic:
no randomness, no time, no network, no input.
"""

LINE = (
    "The Museum of the Year 3000 just won Museum of the Year 3000 for its "
    "star exhibit: a 'Do Not Touch' sign in a glass case, with a smaller "
    "sign underneath reading 'someone touched this in the year 3000'."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
