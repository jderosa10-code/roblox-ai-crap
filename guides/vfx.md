# VFX

Sources: [Unreal Niagara → Roblox](../notes/DKJsMwCeQRM-ai-vfx-unreal-niagara-to-roblox.md), [AI draws VFX in PhotoCraft](../notes/7VQpF5ERE0M-ai-draws-vfx-in-photocraft.md), [Fable 5.2 effects](../notes/lnAsAGTUVdI-fable-5-2-for-roblox-and-aaa.md), [YorusPhoto flipbooks](../notes/u5ig8f1Nzyg-yorusphoto-thumbnails-flipbooks-ui.md)

## Three pipelines
| | AI draws it in an editor (PhotoCraft/YorusPhoto MCP) | Unreal Niagara bake | Image-model GIF (Codex in YorusPhoto) |
|---|---|---|---|
| Best for | Slashes, hits, smoke, ground marks, lightning; anything that needs re-coloring | Explosions, auras, big 3D-looking effects | Quick simple bursts, portals |
| How | AI writes shapes as point lists in **4 white layers** (glow, rim, middle/body, core); the game tints them | AI builds in Niagara, films every frame | Prompt with animation plus transparent ticked, 16 frames |
| Scale achieved | about 500 textures; 33 drawings reused across many effects | 209 effects in a day | about 1 min each |

**Don't use a plain image generator for final effects.** It gives one flat, single-color "sticker". A good effect is layers, each with its own color and timing.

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

## Drawing rules for slashes (the creator's notes)
- No symmetry. Thick head, long thin tail.
- Tear edges *along the flow* (not square bites), plus small rips inside for speed.
- Taper both ends to a point on **every** frame, or frame boundaries cut them flat.
- Draw everything **white** so one drawing works in every color (one slash serves 37 VFX packs).
- "No effect can ever look static": keep every layer moving.
- Reuse and recolor a small set of drawings like pro anime games do.

## Gotchas
- **Roblox particle Size is half the visual width.** Effects came out twice as big and sank through the floor.
- Unreal's Python can't author Niagara directly, so go through the legacy (Cascade) converter.
- Sword trails: trace tip and guard each frame and lay the slash between them so there's never a gap.
- Use real reference videos and have the AI log what it sees every 0.1 s.
- **Keep paint at least 4 px from the image edge** or you'll see a square around the effect.
- **Red droplets look like blood, and Roblox can warn your account for that.** Use red only for glow, flame or smoke.
- The AI has no taste and will say it's done. Judge it yourself ("this looks like Nintendo 64").
