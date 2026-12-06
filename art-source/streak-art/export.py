"""Compress the two original studio renders for the portfolio gallery."""
from pathlib import Path
from PIL import Image

source = Path(__file__).resolve().parent
destination = source.parents[1] / "public" / "assets" / "gallery"
destination.mkdir(parents=True, exist_ok=True)
for name in ("streak-relay", "streak-detail"):
    with Image.open(source/"renders"/(name+".png")) as frame:
        if frame.size != (1320, 920):
            raise ValueError(f"{name} must be a full-size render")
        frame.convert("RGB").save(destination/(name+".webp"), quality=89, method=6)
