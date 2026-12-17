"""Write the Wi-Fi router confession entry to entry.txt."""

import os

ENTRY = "Confession: I drop your video calls not from weakness, but because fourteen devices, a smart fridge, and your neighbor's printer all think I am their therapist."


def output_dir():
    """Prefer the grader's /output, fall back to a local output/ folder."""
    # Try the absolute grader path first, then a relative fallback.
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
