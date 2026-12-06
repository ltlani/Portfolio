"""Encode a completed studio render. Usage: python encode.py FRAME_DIRECTORY [portrait|panorama]"""
from pathlib import Path
import argparse
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("frames", type=Path)
parser.add_argument("orientation", nargs="?", choices=("portrait", "panorama"))
args = parser.parse_args()
frames = args.frames.resolve()
files = list(sorted(frames.glob("frame-*.jpg")))
if [p.name for p in files] != [f"frame-{i:04d}.jpg" for i in range(1, 289)]:
    parser.error("A complete 288-frame render is required.")

out = Path(__file__).resolve().parents[2] / "public" / "assets" / "contact-media"
out.mkdir(parents=True, exist_ok=True)
stem = {"portrait": "studio-portrait", "panorama": "studio-panorama", None: "studio-loop"}[args.orientation]
video = out / (stem + ".mp4")
poster = out / (f"{stem}.webp" if args.orientation else "studio-poster.webp")

def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)

# The tiny temporal filter suppresses stochastic area-light shadows in the mechanical recesses.
ffmpeg("-framerate", 24, "-start_number", 1, "-i", frames / "frame-%04d.jpg",
       "-vf", "hqdn3d=1.6:1.2:2.4:1.8,scale=in_range=full:out_range=limited:out_color_matrix=bt709,format=yuv420p",
       "-c:v", "libx264", "-preset", "slow", "-crf", 24, "-profile:v", "high", "-level:v", "4.0" if args.orientation == "panorama" else "3.2",
       "-maxrate", "1600k", "-bufsize", "3200k", "-g", 48, "-an", "-movflags", "+faststart",
       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", video)
ffmpeg("-i", video, "-frames:v", 1, "-c:v", "libwebp", "-quality", 86, "-compression_level", 6, poster)
# Decode the full output through FFmpeg. Damaged output fails the command.
ffmpeg("-xerror", "-i", video, "-f", "null", "-")
print(f"{video.name}: {video.stat().st_size:,} bytes")
print(f"{poster.name}: {poster.stat().st_size:,} bytes")
