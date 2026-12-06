# Streak Relay

Two original product illustrations for Ouadie Laachkar’s Snapchat Automator gallery entry. The software discovers active streak chats, schedules sends and checks delivery. The 22h marking comes from its documented scheduling interval. [Project README](https://github.com/ltlani/snapchat-automator)

The artwork imagines that process as a miniature postal dispatch machine. A charcoal card feeds through a roller and an envelope emerges from the lower tray. The second view lifts a service hatch and shows the clockwork mechanism. The machine is a visual metaphor. Neither image depicts a device built by Ouadie or a Snapchat interface.

## Files

| Output | Image | Suggested alternative text |
| --- | --- | --- |
| `public/assets/gallery/streak-relay.webp` | 1320 × 920, three-quarter studio view | Yellow mechanical dispatch machine illustration with a black Streak card, paper envelope and 22-hour dial. |
| `public/assets/gallery/streak-detail.webp` | 1320 × 920, service view | Close-up of the illustrative machine’s open service hatch, brass gear train and 22-hour dial. |

## Reproduce

From the repository root, render with Blender 5.3 and export with Python and Pillow.

```sh
blender -b --python art-source/streak-art/render.py
python art-source/streak-art/export.py
```

Add `-- --draft` to the Blender command for faster proofs. Intermediate PNGs stay in the ignored renders directory. All geometry, materials, dial markings, labels, flame artwork, lighting and camera setups are defined in the render script. The font outlines use Blender’s bundled Bfont. No project screenshots or third-party models are incorporated.
