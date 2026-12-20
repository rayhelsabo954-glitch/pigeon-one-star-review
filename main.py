"""One Line: The Funniest Excuse for Being Late to Work.

Prints a single excuse, at most 160 characters.
"""

# The joke: a rideshare-style one-star review, but the passenger is a pigeon.
EXCUSE = (
    "Sorry I'm late — a pigeon hitched a ride on my car roof, "
    "and I drove slow so my tiny passenger wouldn't leave a one-star review."
)


def main() -> None:
    assert len(EXCUSE) <= 160, len(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
