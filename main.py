"""Entry for make.fun bounty u-shino-name-the-final-boss-bba81f6d.

Writes one original final-boss name to /output/entry.txt.
Deterministic, standard library only.
"""

from pathlib import Path

# Candidate names drafted for this entry:
# - Mother of Ending
# - The Ninth Bell
# - Pale Cartographer
# - Vesper Null
# - Sable Verdict
# - The Last Chorus
# - Nullmother
# Strongest pick: Mother of Ending (epic aloud, memorable, final-boss scale).
# Sharpened once: plural "Endings" — she mothers every ending, not just one,
# which lands harder as the last encounter of a game.

BOSS_NAME = "Mother of Endings"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(BOSS_NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
