"""Kitchen Perfumery: An Inspired-By Black Opium Recipe (max 1000 chars).

Writes one beginner DIY perfume recipe to /output/entry.txt.
"""

import os

ENTRY = (
    "Midnight Coffee Vanilla (inspired by Black Opium, not affiliated) - "
    "100g batch, 15% scent.\n"
    "Weigh: perfumer's alcohol 85.0g; black coffee absolute 3.0g; "
    "vanilla absolute 2.5g; jasmine absolute 1.5g; orange blossom "
    "absolute 1.5g; pear accord (ethyl decadienoate 10% in DPG) 1.0g; "
    "pink pepper essential oil 1.0g; patchouli essential oil 2.0g; "
    "cedarwood essential oil 2.5g.\n"
    "Method: put scent materials in a clean glass beaker, stir until "
    "blended, add alcohol slowly, stir 1 minute. Pour into a dark glass "
    "spray bottle; label and date it. Macerate 14 days in a cool dark "
    "place, shaking gently daily; cure 7 more days, then chill 2 hours "
    "and coffee-filter if cloudy.\n"
    "Safety: flammable; keep from flame, eyes and children; do not "
    "ingest. Check supplier IFRA limits. Patch-test one spray inside "
    "the elbow, wait 24 hours; stop if redness or itching. "
    "Coffee-vanilla leads, pear and pink pepper lift, jasmine/orange "
    "blossom form the heart, patchouli/cedar the dry-down."
)


def validate(text: str) -> str:
    """Return the stripped text, enforcing the 1-1000 character rule."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert len(cleaned) <= 1000, (
        f"entry is {len(cleaned)} characters, over the 1000 limit"
    )
    return cleaned


ENTRY = validate(ENTRY)


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
