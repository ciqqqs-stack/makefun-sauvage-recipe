"""Sauvage at Home: One DIY Recipe.

Writes a single short DIY recipe that recreates the Dior Sauvage scent
at home from its public notes (Calabrian bergamot top; Sichuan pepper,
lavender and star anise heart; ambroxan and vanilla base) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Deterministic, no randomness, Python 3.13 standard library only.
"""

import os

HEADER = "DIY Sauvage-style EDP - 30 ml, 18% (inspired-by, not the commercial formula)."

CONCENTRATE = """CONCENTRATE (108 drops = 5.4 ml; 20 drops = 1 ml):
Base first: ambroxan 10% solution 24 drops; vanilla absolute 20 drops.
Heart: lavender oil 20 drops; Sichuan pepper oil 12 drops; star anise oil 8 drops.
Top last: Calabrian bergamot oil 24 drops."""

METHOD = """METHOD: 1) Blend base oils in a dark glass bottle, add heart oils, then bergamot; swirl gently. 2) Add 24.6 ml perfumer's alcohol (95%); cap, shake 30 s. 3) Macerate 4 weeks in a cool dark place; shake gently every 3 days. 4) Chill 24 h, filter through a coffee filter, bottle. Final concentration: 18% EDP."""

SAFETY = """SAFETY: Patch test one drop on the inner arm, wait 24 h. Alcohol is flammable: no open flame, mix in a ventilated room. Bergamot is phototoxic: keep sprayed skin out of sun; use bergamot FCF if possible. Store in dark glass, away from heat and children; never on broken skin."""

# The final entry is the four named sections joined with blank lines.
RECIPE = "\n\n".join([HEADER, CONCENTRATE, METHOD, SAFETY])

# The six public Dior Sauvage notes the recipe must cover.
SCENT_NOTES = (
    "bergamot",
    "Sichuan pepper",
    "lavender",
    "star anise",
    "ambroxan",
    "vanilla",
)

# Required elements the competition asks for in a complete recipe.
REQUIRED_ELEMENTS = {
    "proportions": "drops",
    "mixing order": "Base first",
    "maceration": "Macerate 4 weeks",
    "dilution": "18% EDP",
    "safety": "SAFETY:",
}


def validate(text: str) -> None:
    """Check the entry against the competition gate before writing."""
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    lowered = text.lower()
    for note in SCENT_NOTES:
        assert note.lower() in lowered, f"missing scent note: {note}"
    for element, marker in REQUIRED_ELEMENTS.items():
        assert marker in text, f"missing required element: {element}"


def main() -> None:
    validate(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
