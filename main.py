"""Emit one candid line about productive procrastination.

Running this module stores the sentence in the entry output file,
preferring the shared /output directory when it can be used.
"""

from pathlib import Path

EXCUSE = (
    "I spent three days on every small task around the hard part, "
    "so the easy 10% is beautifully finished and the rest is untouched."
)


def output_candidates() -> tuple[Path, Path]:
    """Return output locations in order of preference."""
    return Path("/output/entry.txt"), Path("output/entry.txt")


def save_excuse() -> Path:
    """Write the excuse to the best available output location."""
    for candidate in output_candidates():
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(EXCUSE + "\n", encoding="utf-8")
        except OSError:
            continue
        return candidate
    raise OSError("no writable output location found")


if __name__ == "__main__":
    save_excuse()
