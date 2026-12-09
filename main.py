# Perfume entry: one line describing the making.
# Steep, rest, filter, bottle.
from pathlib import Path
import os

RECIPE = (
    "Madam Moiselle begins as petals and peel steeped in alcohol, rested until the sharp edges soften, "
    "then filtered and bottled — a garden taught to whisper, worn close like a secret."
)


def bottle() -> Path:
    assert len(RECIPE) <= 280
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    result = directory / "entry.txt"
    result.write_text(RECIPE + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    bottle()
