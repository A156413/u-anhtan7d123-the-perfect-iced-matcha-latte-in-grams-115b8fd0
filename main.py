#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Writes one short recipe (<=500 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable.
Stdlib only.
"""

import os
import sys

# Every ingredient in grams, plain whisking + layering steps, and one
# temperature tip (75 C water; boiling water makes matcha bitter).
# Ratios: 4g matcha whisked in 40g water (1:10) over 180g milk.
ENTRY = """Perfect Iced Matcha Latte (1 glass)
Sift 4g ceremonial matcha into a bowl. Add 40g water at 75°C (never boiling — it turns bitter) and whisk in a fast W motion for 20 seconds until glossy foam forms, no clumps.
Stir 10g honey into 180g cold milk. Fill a glass with 120g ice, pour in the milk, then slowly pour the matcha over the back of a spoon for clean green-white layers. Sip, then stir."""

MAX_CHARS = 500


def validate(text: str) -> None:
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars, limit {MAX_CHARS}"
    for token in ("4g ceremonial matcha", "40g water", "180g cold milk",
                  "10g honey", "120g ice", "whisk", "75°C",
                  "back of a spoon", "layers"):
        assert token in text, f"missing required element: {token}"


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> int:
    validate(ENTRY)
    if "--check" in sys.argv:
        print(f"ok: {len(ENTRY)} chars (limit {MAX_CHARS})")
        print(ENTRY)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
