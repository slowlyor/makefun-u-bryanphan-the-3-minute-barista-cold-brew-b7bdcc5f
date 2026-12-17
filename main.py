"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

# Revised to spend the spare characters on repeatability: filtered water,
# the jar as the steeping vessel, and a clearer statement of the secret —
# never squeezing the filter, so bitter fines stay out of the concentrate.
# Ratios: 100g coffee to 500g water is 1:5; diluted 1:2 before drinking.
RECIPE = (
    "Stir 100g coarse, breadcrumb-size coffee into 500g filtered water "
    "(1:5) in jar; cover, steep 16h at 20°C. Paper-filter; never "
    "squeeze: bitter fines stay out. Dilute 1:2 over ice."
)

MAX_CHARS = 180


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path


def main():
    if not 1 <= len(RECIPE) <= MAX_CHARS:
        raise ValueError(f"recipe must be 1-{MAX_CHARS} characters")
    path = write_entry(RECIPE)
    print(RECIPE)
    print(f"{len(RECIPE)} characters -> {path}")


if __name__ == "__main__":
    main()
