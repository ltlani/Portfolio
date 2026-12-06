"""Draw the display texture sequence for the native Blender set."""

import math
from pathlib import Path
import sys
import re
from PIL import Image, ImageDraw, ImageFont

out = Path(sys.argv[1]) / "display"
out.mkdir(parents=True, exist_ok=True)
font_dirs = (Path("C:/Windows/Fonts"), Path("/usr/share/fonts/truetype/dejavu"))


def font(size):
    for root, name in [(font_dirs[0], "consola.ttf"), (font_dirs[1], "DejaVuSansMono.ttf")]:
        if (root / name).is_file():
            return ImageFont.truetype(str(root / name), size)
    return ImageFont.load_default(size=size)


regular, small, bar = font(57), font(30), font(36)
lines = [
    "async function run(job) {",
    "  const agent = await",
    "    connect(job.id);",
    "",
    "  return agent.run(job);",
    "}",
]
palette = {
    "async": "#c89cf6",
    "function": "#c89cf6",
    "return": "#e6a3b4",
    "const": "#c89cf6",
    "await": "#c89cf6",
    "connect": "#f2cd84",
    "run": "#f2cd84",
    "agent": "#a8c9ef",
    "job": "#a8c9ef",
    "id": "#7fd9c2",
}
for frame in range(114):
    image = Image.new("RGB", (1120, 666), "#16232f")
    d = ImageDraw.Draw(image)
    d.rectangle((0, 0, 1120, 70), fill="#21313f")
    d.rectangle((0, 70, 80, 666), fill="#1b2a37")
    d.text((40, 13), "workspace.ts", font=bar, fill="#e1e9ed")
    for x, col in [(1018, "#9eb1bf"), (1060, "#d1af82")]:
        d.ellipse((x, 28, x + 13, 41), fill=col)
    # A complete opening line, a brief deletion, then a fresh typed pass.
    t = frame / 114
    if t < 0.14:
        count = round(len(lines[4]) - 12 * t / 0.14)
    elif t < 0.72:
        count = round((len(lines[4]) - 12) + 12 * (t - 0.14) / 0.58)
    else:
        count = len(lines[4])
    source = lines.copy()
    source[4] = source[4][:count]
    d.rounded_rectangle((82, 407, 1120, 474), radius=4, fill="#233746")
    for i, line in enumerate(source):
        y = 100 + i * 73
        d.text((29, y + 15), str(i + 1), font=small, fill="#8097a8")
        x = 100.0
        for token in re.findall(r"\w+|[^\w]+", line):
            d.text((x, y), token, font=regular, fill=palette.get(token, "#dfebee"))
            x += d.textlength(token, font=regular)
        if i == 4 and (frame // 10) % 2 == 0:
            d.rectangle((x + 3, y + 10, x + 8, y + 59), fill="#8ddcc4")
    d.rectangle((0, 607, 1120, 666), fill="#294248")
    d.text((35, 617), "main", font=small, fill="#b5e3d1")
    d.text((933, 617), "TS", font=small, fill="#b5e3d1")
    image.save(out / f"code-{frame + 1:04d}.png", compress_level=2)
