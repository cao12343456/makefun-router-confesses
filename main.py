"""Write the router confession entry to /output/entry.txt."""

# Entry: the router confesses it is therapist to fourteen devices and a fridge.

import os

ENTRY = "Confession: I drop your video calls not from weakness, but because fourteen devices, a smart fridge, and your neighbor's printer all think I am their therapist."


def output_dir():
    """Resolve where entry.txt goes: /output, or output/ as a fallback."""
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
