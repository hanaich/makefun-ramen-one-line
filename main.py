"""One-line ramen recipe entry.

Writes a single sentence (<=200 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable.
"""

import os

# Polished from the 202-char draft to 197 chars: "hot" stock (tempering
# implies gradual addition), "fresh" names the noodle, "90s" keeps the
# exact timing, "crown" gives the toppings a memorable finish.
ENTRY = (
    "Whisk egg yolk, 1 tbsp Kewpie mayo, 2 tbsp miso, garlic and chili crisp "
    "in a hot bowl, temper with 500ml hot chicken stock, add fresh ramen "
    "boiled 90s, crown with 6½-minute egg, scallions and corn."
)


def write_entry() -> str:
    """Write ENTRY (no trailing newline, so the gate counts it exactly)."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"gate: {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.count(".") == 1, "one sentence, one line"
    path = write_entry()
    with open(path, encoding="utf-8") as fh:
        readback = fh.read()
    assert readback == ENTRY, "readback mismatch"
    print(f"{path}: {len(readback)} chars verified")


if __name__ == "__main__":
    main()
