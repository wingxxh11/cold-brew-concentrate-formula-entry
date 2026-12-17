"""Write the cold brew concentrate recipe to entry.txt.

The recipe is a leave-the-fines decant: after a measured 1:8
fridge steep, the concentrate is gravity-filtered and the last
30g stays behind with the fines, so the muddy, bitter fraction
never reaches the glass.
"""

import os

ENTRY = (
    "80g coarse coffee (breadcrumbs)+640g cold water, 1:8 "
    "in jar. Stir 10s, lid, fridge 16h. Gravity-filter; "
    "leave the last 30g. Dilute 1:1 over ice. "
    "Secret: fines stay, no bitter mud."
)

# Sealed gate: UTF-8 text of 1 to 180 characters.
MAX_CHARACTERS = 180


def check_entry(text):
    """Fail loudly if the recipe breaks the gate or an anchor."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARACTERS, "outside 1-180 gate"
    # 179 chars + the trailing newline lands the file exactly
    # on the 180 cap, so the gate holds either way it counts.
    assert len(text) == 179, "entry pinned at 179 chars"
    # The judged specifics: exact grams and ratio, grind cue,
    # timed stir and steep, measured fines sacrifice, dilution,
    # one bitterness secret. Pinning them stops a later edit
    # drifting the mechanism.
    for anchor in (
        "80g coarse coffee (breadcrumbs)",
        "640g cold water, 1:8",
        "Stir 10s, lid, fridge 16h",
        "Gravity-filter; leave the last 30g",
        "Dilute 1:1 over ice",
        "Secret: fines stay, no bitter mud.",
    ):
        assert anchor in text, f"missing anchor: {anchor}"


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR, else write under /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
