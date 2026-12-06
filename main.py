"""make.fun bounty entry: BTC call for 8 December 2026.

Assembles the entry text from named parts and writes it to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
"""

import os

PRICE_CALL = "$41,800 at 00:00 UTC on 8 December 2026."
SETUP = (
    "After breaking $50,990, forced liquidations cascade through "
    "weekend-thin order books while spot buyers wait below $42,000,"
)
MECHANISM = "so each bounce is sold into the $40,000-$42,000 demand zone."

ENTRY_PARTS = [PRICE_CALL, SETUP, MECHANISM]

ENTRY_TEXT = " ".join(ENTRY_PARTS)

EXPECTED_LENGTH = 224


def build_entry() -> str:
    """Assemble the entry text by joining its named parts."""
    return " ".join(ENTRY_PARTS)


def main() -> None:
    text = build_entry()
    assert len(text) == EXPECTED_LENGTH, (
        f"entry length {len(text)} != {EXPECTED_LENGTH}"
    )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
