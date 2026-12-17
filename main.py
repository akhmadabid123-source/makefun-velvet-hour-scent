"""Luxury vanilla-coffee room scent from ordinary kitchen ingredients.

Balance by construction: cracked (never ground) beans keep coffee
warm rather than bitter, vanilla goes in off the heat so it leads,
orange peel with no pith lifts the finish, cardamom and salt round
it. Exact quantities, room-only, no solvents, unattended-pan warning.
"""

import os

ENTRY = (
    "Velvet Hour Room Scent. Simmer 750 ml water with 30 g coarsely "
    "cracked coffee beans (never ground), 2 strips orange peel with no "
    "white pith, 1 lightly crushed cardamom pod and a pinch of salt on "
    "the lowest heat for 12 minutes, uncovered. Off the heat, stir in "
    "1 split vanilla pod, scraped, or 2 tsp vanilla extract, and 1 tsp "
    "brown sugar; steep 10 minutes. Strain into a heatproof bowl and "
    "set it in the room, never on skin; do not leave the pan "
    "unattended. To refresh, top up with 250 ml hot water and warm 3 "
    "minutes; halve everything for a small room. Vanilla arrives "
    "first, coffee warms underneath, orange lifts the finish — a hotel "
    "lobby at midnight, not a coffee shop at noon."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
