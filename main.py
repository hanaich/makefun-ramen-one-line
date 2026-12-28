"""One-line ramen recipe entry (v2 resubmit line).

Writes a single sentence (198 of <=200 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable. The line
is a complete cook-tonight recipe: scalded-bowl yolk/Kewpie/miso emulsion
tempered tonkotsu-opaque, measured tare, timed noodles, named toppings.
"""

import os

# v2 (198 chars), sharpened over v1's 197: scalded bowl (not just "hot"),
# chili crisp measured at 1 tsp, noodle weight named (120g), the emulsion's
# payoff made visual ("tonkotsu-opaque"), nori in place of generic corn.
ENTRY = (
    "Scald bowl, whisk yolk, 1 tbsp Kewpie, 2 tbsp miso, garlic, 1 tsp chili "
    "crisp, temper with 500ml hot chicken stock till tonkotsu-opaque, add "
    "120g ramen boiled 90s, crown 6½-min egg, scallions, nori."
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
