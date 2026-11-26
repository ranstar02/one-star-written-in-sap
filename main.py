"""One Star, Written in Sap — a one-line 1-star review by a houseplant.

Writes the review to /output/entry.txt (falls back to ./output/entry.txt).
"""

import os

ENTRY = "One star. He waters me with leftover coffee because the internet said plants love caffeine. I am a fern, not a barista \u2014 awake, bitter, and dying since March."


def main() -> None:
    assert 1 <= len(ENTRY) <= 279, f"ENTRY must be 1-279 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "ENTRY must not be only whitespace"
    assert "\n" not in ENTRY, "ENTRY must be a single line"
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print(f"Wrote {len(ENTRY)} chars to {path}")
            return
        except OSError:
            continue
    raise OSError("Could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
