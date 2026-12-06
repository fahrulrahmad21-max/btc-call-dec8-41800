"""Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes one line to /output/entry.txt: a definite BTC price number plus a
single sentence of causal reasoning. Gate: 1-280 UTF-8 characters.
"""

import os

PRICE = "$41,800"
MOMENT = "00:00 UTC on 8 December 2026"
REASON = (
    "After breaking $50,990, forced liquidations cascade through "
    "weekend-thin order books while spot buyers wait below $42,000, "
    "so each bounce is sold into the $40,000-$42,000 demand zone."
)

ENTRY = f"{PRICE} at {MOMENT}. {REASON}"

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
