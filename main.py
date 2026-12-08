"""One Packet, One Genius Upgrade.

Writes the one vivid sentence naming the single best real-world
upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt (UTF-8, one line).

The upgrade: bloom the seasoning sachet in hot oil before adding
water — the tempering (tadka) trick. Most cooks dissolve the packet
straight into boiling water; blooming it in smoking oil first wakes
the spices, deepens the broth's colour, and fills the kitchen with
the smell of a night-market stall. One pan, one spoonful of oil,
tonight, no special shopping.
"""

import os

ENTRY = "Bloom the seasoning sachet in a spoonful of smoking oil until it crackles, then add the water — the broth turns brick-red, slick with spice, and smells like a night market."


def main() -> None:
    # Self-check gate (entry.txt must be UTF-8, 1-180 chars, not blank,
    # single line).
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.environ.get("OUTPUT_PATH", os.path.join(output_dir, "entry.txt"))
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        assert f.read().strip() == ENTRY, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
