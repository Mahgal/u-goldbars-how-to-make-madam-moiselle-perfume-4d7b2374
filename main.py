"""How to Make Madam Moiselle Perfume. Writes one entry line to /output/entry.txt."""
import os
LINE = 'Madam Moiselle begins as petals and peel steeped in alcohol, rested until the sharp edges soften, then filtered and bottled — a garden taught to whisper, worn close like a secret.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
