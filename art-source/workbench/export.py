"""Encode registered transparent day plates and save a composite for visual QA."""
from pathlib import Path
from PIL import Image

folder = Path(__file__).parent
renders = folder / "renders"
assets = folder.parents[1] / "public" / "assets" / "workshop"
for stem in ("desk-room", "desk"):
    with Image.open(renders / f"{stem}.png") as image:
        if image.size != (1500, 1200) or image.mode != "RGBA":
            raise ValueError(f"{stem} must be a full-size transparent plate")
        image.save(assets / f"{stem}.webp", quality=89, method=6)
        image.resize((820,656), Image.Resampling.LANCZOS).save(
            assets / f"{stem}-small.webp", quality=86, method=6)

for suffix in ("", "-small"):
    with Image.open(assets / f"desk-room{suffix}.webp") as rear:
        with Image.open(assets / f"desk{suffix}.webp") as front:
            proof = Image.new("RGBA", rear.size, "#eaf1f8")
            proof.alpha_composite(rear)
            proof.alpha_composite(front)
            proof.convert("RGB").save(renders / f"composite{suffix}.jpg", quality=92)
