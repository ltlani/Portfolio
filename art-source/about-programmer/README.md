# Programmer at the desk

The About illustration is an original Blender diorama. A programmer in an indigo overshirt and glasses looks toward an editor, types with both hands, and shifts posture. The figure has a 960 × 760 transparent WebP base. On entry, a 4.75-second H.264 layer animates the hands, head and monitor. The page shows the still when reduced motion or data saving is enabled.

## Scene and motion

[render.py](render.py) constructs the figure, hair, glasses, articulated fingers, clothes, five-castor chair, keyboard, monitor, notebook, coffee cup and desk. The hands oscillate independently. Each finger has its own animation phase, selected keys depress, the torso breathes and the head turns toward the screen. The illustration represents the act of programming.

[screen.py](screen.py) draws the 114 editor frames used as an image-sequence texture on the three-dimensional monitor. The short TypeScript example is original illustrated content. The screen lettering uses the local operating system's monospace font during rendering. A supported font is named in the script and no font file is distributed.

The oak veneer comes from the same existing CC0 texture used on the hero desk. The rest of the materials, figure and furniture were modelled for this illustration. [Wood source and credit](../workbench/README.md#assets-and-rights)

## Light and compositing

The Cycles ground catcher records the broad cast shadows. The composite separates their soft falloff from the small areas where the castors, rubber desk feet and shoe soles touch the floor. Blender projects those contact positions onto the ground for the encoder. The exposure falls off around the furniture, with progressively wider diffusion away from the contact points.

The WebP carries the complete figure and semi-transparent shadow. The 696 × 464 motion layer sits at (152, 64) in the 960 × 760 scene. An alpha mask built from all 114 foreground silhouettes keeps blank space around the moving subjects transparent on the page. The full ground shadow always comes from the same WebP. This also keeps standard H.264 playback available across browsers. If the browser lacks CSS image masks, it displays the complete still.

## Rebuild

Run from the repository root with Python, Pillow, NumPy, Blender 5.3 and FFmpeg. Use an output directory outside the repository. The portrait is a full 3D render. A separate Cycles pass produces the shadow and the projected floor-contact coordinates. EEVEE renders the foreground motion.

```powershell
$frames = Join-Path $env:TEMP 'about-programmer-studio'
python -B art-source/about-programmer/screen.py $frames
blender -b --factory-startup --disable-autoexec -P art-source/about-programmer/render.py -- $frames shadow
blender -b --factory-startup --disable-autoexec -P art-source/about-programmer/render.py -- $frames
python -B art-source/about-programmer/encode.py $frames
```

Append `proof` after the directory in the foreground Blender command to render samples at frames 1, 45 and 79. [encode.py](encode.py) writes the transparent WebP still and motion mask, encodes the cropped 24 fps yuv420p H.264 stream with front-loaded metadata and decodes the complete MP4 to verify it. [Web assets](../../public/assets/about-programmer/)
