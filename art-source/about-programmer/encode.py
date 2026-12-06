"""Build the transparent About poster and a small H.264 patch for the moving subjects."""

import argparse
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageChops, ImageFilter

HERE = Path(__file__).resolve().parent
DEST = HERE.parents[1] / "public" / "assets" / "about-programmer"
SIZE = (960, 760)
FRAMES = 114
# Screen, torso, hands and hair sit inside this crop; scene geometry below it stays in the poster.
MOTION = (152, 64, 848, 528)


def ground_plate(folder):
    with Image.open(folder / "shadow.png") as picture:
        mask = picture.convert("RGBA").getchannel("A")
    native = np.asarray(mask.filter(ImageFilter.GaussianBlur(1.8)), dtype=float) / 255
    diffuse = np.asarray(mask.filter(ImageFilter.GaussianBlur(8)), dtype=float) / 255
    y, x = np.mgrid[0 : SIZE[1], 0 : SIZE[0]]

    def falloff(cx, cy, rx, ry):
        return np.maximum(0, 1 - ((x - cx) / rx) ** 2 - ((y - cy) / ry) ** 2)

    # Keep a softly scattered occlusion pool around the furniture's projected floor area.
    # Preserve the short, dense part of the ray-traced shadow directly below its surfaces.
    spread = 0.53 * np.maximum(diffuse - 0.05, 0) ** 1.2 * falloff(477, 611, 467, 150) ** 1.25
    short = 0.62 * np.maximum(native - diffuse * 0.78, 0) ** 1.3
    chair = 0.16 * native * falloff(317, 618, 189, 83) ** 0.9
    frame_fade = np.minimum(1, 4 * falloff(491, 612, 537, 186)) ** 2
    darkness = np.clip((spread + short + chair) * frame_fade, 0, 0.68)

    # Modelled desk feet and castors have small, distinct points of contact with the ground.
    # Strength and shape follow the contact material and the orthographic ground projection.
    footprints = {"desk": (8.2, 2.4, 0.45), "wheel": (6.6, 2.1, 0.49), "shoe": (18.0, 3.0, 0.29)}
    for support in json.loads((folder / "floor-contacts.json").read_text()):
        rx, ry, strength = footprints[support["kind"]]
        dx, dy = x - support["x"], y - support["y"]
        occlusion = strength * np.exp(-0.5 * ((dx / rx) ** 2 + ((dy + 0.06 * dx) / ry) ** 2))
        darkness = 1 - (1 - darkness) * (1 - occlusion)
    result = Image.new("RGBA", SIZE, (48, 63, 74, 0))
    result.putalpha(Image.fromarray(np.uint8(np.clip(darkness, 0, 1) * 255)))
    return result


def make_motion_matte(files):
    # The union covers every silhouette (including moving fingers). A 1px guard preserves
    # antialiasing while keeping blank monitor/arm interspaces genuinely transparent.
    coverage = Image.new("L", (MOTION[2] - MOTION[0], MOTION[3] - MOTION[1]), 0)
    for f in files:
        with Image.open(f) as raw:
            coverage = ImageChops.lighter(coverage, raw.getchannel("A").crop(MOTION))
    expanded = coverage.filter(ImageFilter.MaxFilter(3))
    # Blend back into the stationary plate on the chair base at the lower crop boundary.
    y = np.arange(expanded.height)[:, None]
    fade = np.clip((expanded.height - 1 - y) / 9, 0, 1)
    return Image.fromarray(np.uint8(np.asarray(expanded) * fade))


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    folder = parser.parse_args().work.resolve()
    files = [folder / f"person-{i:04d}.png" for i in range(1, FRAMES + 1)]
    if not all(p.is_file() for p in files):
        parser.error("Render all 114 foreground frames before encoding.")
    DEST.mkdir(exist_ok=True, parents=True)
    ground = ground_plate(folder)
    with Image.open(files[0]) as opening:
        poster = Image.alpha_composite(ground, opening.convert("RGBA"))
    poster.save(DEST / "programmer.webp", quality=92, method=6, alpha_quality=100)

    matte = make_motion_matte(files)
    mask_image = Image.new("RGBA", matte.size, "white")
    mask_image.putalpha(matte)
    mask_image.save(DEST / "programmer-motion-mask.webp", lossless=True, method=6)

    # Browsers decode standard H.264 on a transparent CSS image matte. Only the small areas
    # exposed by moving silhouettes use a page-colour underlay within this cropped stream.
    with tempfile.TemporaryDirectory(prefix="ouadie-about-encode-") as tmp:
        movie = Path(tmp) / "programmer.mp4"
        width, height = matte.size
        cmd = [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            "-s:v",
            f"{width}x{height}",
            "-r",
            "24",
            "-i",
            "pipe:0",
            "-vf",
            "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v",
            "libx264",
            "-preset",
            "slow",
            "-crf",
            "20",
            "-maxrate",
            "1200k",
            "-bufsize",
            "1800k",
            "-profile:v",
            "high",
            "-level:v",
            "3.1",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-g",
            "48",
            "-an",
            "-movflags",
            "+faststart",
            str(movie),
        ]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        background = Image.new("RGBA", SIZE, "#eaf1f8")
        background.alpha_composite(ground)
        with proc.stdin:
            for path in files:
                with Image.open(path) as raw:
                    rgb = (
                        Image.alpha_composite(background, raw.convert("RGBA"))
                        .crop(MOTION)
                        .convert("RGB")
                    )
                proc.stdin.write(rgb.tobytes())
        if proc.wait():
            raise RuntimeError("MP4 encoding failed.")
        ffmpeg("-xerror", "-i", movie, "-f", "null", "-")
        (DEST / "programmer.mp4").write_bytes(movie.read_bytes())
    for name in ("programmer.webp", "programmer-motion-mask.webp", "programmer.mp4"):
        print(f"{name}: {(DEST / name).stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
