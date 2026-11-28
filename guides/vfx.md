# VFX

Sources: [Unreal Niagara → Roblox](../notes/DKJsMwCeQRM-ai-vfx-unreal-niagara-to-roblox.md), [YorusPhoto flipbooks](../notes/u5ig8f1Nzyg-yorusphoto-thumbnails-flipbooks-ui.md)

## Two pipelines
| | Unreal Niagara bake | Image-model GIF (Codex in YorusPhoto) |
|---|---|---|
| Quality | Highest, real 3D motion | Good for simple bursts, slashes, portals |
| Setup | Unreal project plus an AI-built capture tool | YorusPhoto plus a ChatGPT plan |
| Per effect | about 30 s per bake, 1–8 tries | about 1 min |

Both end the same way: **16 frames, a 4×4 sheet, on a ParticleEmitter with `FlipbookLayout = Grid4x4`.** Longer effects chain several sheets (48 frames is 3 sheets).

## Making it look anime
- Flat colors: **3 tones lit from one side**, with a white/yellow core, red/orange outside, cooling to almost black.
- Lumpy outline with holes eating in, so it breaks apart like cloud.
- **Full brightness on frame 1, then hard cut. Never fade.**
- Keep shapes changing every few frames (flash, don't bounce), and redraw the edges each frame so they crackle.
- Add sub-effects: shock rings, dust, wind lines, sparks.

## Clean transparency
- Render every frame on **black and on white**. The difference gives exact alpha.
- For image-model effects, prompt **"no smoke, no haze, nothing touching the frame's edges"**, or you'll see square edges in Roblox.

## Timing
- 20–30 fps playback.
- Loops: blend the last frames into the first.
- One-shots: skip frame 1 (warm-up leftovers).

## Gotchas
- **Roblox particle Size is half the visual width.** Effects came out twice as big and sank through the floor.
- Unreal's Python can't author Niagara directly, so go through the legacy (Cascade) converter.
- Sword trails: trace tip and guard each frame and lay the slash between them so there's never a gap.
- Use real reference videos and have the AI log what it sees every 0.1 s.
