"""Golden Melt Cheeseburger: one classic fast-food recipe in one line."""

import os

# The classic build, in cooking order: toasted soft bun, thin salted beef
# patty, gooey American cheese, crisp pickles, diced onion, ketchup, mustard.
RECIPE = (
    "Toast a soft plain bun; sear salted 45g thin beef patty 90s/side, "
    "melt gooey American cheese, add 2 crisp pickle chips, "
    "1 tsp diced onion, ketchup & mustard."
)


def main() -> None:
    """Write the single-line recipe to the grader's output directory."""
    assert 1 <= len(RECIPE) <= 160, len(RECIPE)
    assert "\n" not in RECIPE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Clean only the contents, never the output directory itself: in the
    # grader it is a mount point and removing it would fail.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    # No trailing newline: the recipe alone is the entry, byte for byte.
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
