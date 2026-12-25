import os
from pathlib import Path

LINES = [
    "A candid, unposed moment of an ordinary person in the middle of a small everyday action, soft window light, shot on 35mm film, natural skin, unforced expression, shallow depth of field",
    "Rich tactile textures, layered foreground-midground-background composition, muted true-to-life colors, gentle film grain, no text, no watermark, no logo, no extra fingers",
]

def main():
    text = "\n".join(LINES)
    assert len(text.splitlines()) == 2
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(text + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()

# Nothing Posed: candid, unposed, natural-light image prompt that always works.
