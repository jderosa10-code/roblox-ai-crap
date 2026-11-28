# Fable 5.2 is insane for Roblox and AAA game developers

- **Video:** https://www.youtube.com/watch?v=lnAsAGTUVdI (9:22)
- **Topics:** AI 3D modeling via Blender Python, stylized brush-stroke texturing, outfits on the Roblox body, layered VFX, modular building kits, model cost comparison
- **Transcript:** [`transcripts/lnAsAGTUVdI.txt`](../transcripts/lnAsAGTUVdI.txt)

## Summary

What Claude Fable 5.2 built for the creator's untitled FPS: weapons, outfits, effects and the map. Each is shown next to its concept art, and the video compares token use and weekly-limit cost against Opus 5.5. **Verdict:** use Fable for anything you have to look at (art, models, effects), and Opus 5.5 for code, reading and research.

## Setup used
- **3 Claude sessions in parallel** (weapons, outfits and buildings, effects). Each session spawned its own builders, one per model.
- Concept art comes from image generation, not Fable. **Fable's job is turning each picture into a real 3D model, with no 3D generator.**

## Weapons (89 so far)
- Fable writes a **Python recipe and Blender builds the model** piece by piece.
- Then it **paints it brush stroke by brush stroke** in YorusPhoto (the creator's PhotoCraft fork), "like a person would". **This is the key to stylized textures.** The katana alone is 2,000+ strokes.
- Each weapon gets 3 skins plus its moves (fire, reload, magazine drop).
- Misses: a Tommy gun drum facing the wrong way (cut), and one sticky bomb it refused to make.
- **Tell your AI:** "Build this concept as a model in Blender with Python, paint it with brush strokes and show it to me next to the concept."

## Outfits (clothes and armor on the Roblox body)
- Same pipeline. **Every piece rides one body part** so it moves with it.
- First versions looked like painted boxes. Fix: **"add more depth like the concept art. If everything has the same depth, it looks like a texture."** Now coats stand off the body, collars lean out and skirts flare.
- The first outfit took 2 rounds and almost 2 h. With it as a template, the next ones took about 25 min each.
- **Tell your AI:** "Build this outfit as pieces on the Roblox body, same paint style, and hide the player's own clothes under it."

## Effects (drawn, not generated)
- Fable places every brush flick in YorusPhoto, in **4 layers: glow, rim, middle, core**. The game colors them.
- It studied how pro anime games build effects layer by layer.
- "No effect can ever look static." Its next effect was two perfectly static rectangles. Fixed.
- Blasts, slams, beams, heals and a blink, all from **33 drawn pictures reused and recolored** like the pros do.
- **Tell your AI:** "Draw this effect in PhotoCraft as brush strokes in four layers, then move it the way the game will, and show me."

## The map (two passes)
- **Pass 1 (draft, medium effort):** a kit of walls, floors, windows, doors and stairs, 5–15 min per piece, snapped into whole buildings inside and out. The Spice Hall is 167 kit pieces.
- **Pro tip: do the first pass on low effort or a cheaper model, then the final pass on the expensive one.**
- **Pass 2 (max effort):** started from **one hero wall** (thicker, layered, sloped base, beam ends, rounded top, 6,000+ strokes). That wall became the style for the whole kit. The Fable week ran out halfway, and Opus 5.5 (also on max) finished it. The Spice Hall became 364 pieces.
- **Tell your AI:** "Make me a kit of building pieces on a grid, then build this building from it, outside and inside."

## Tokens and cost
- About 1.5 days of work: about **17M tokens written, about 2.5B read** (it re-reads its work every step).
- Ultra plan ($200/mo). **Fable has its own weekly limit on top of the normal one, and Opus doesn't touch the Fable limit**, so research and code ran on Opus while the Fable week went to art.
- One weapon is about 1–3% of the Fable week. With 20 builders at once it went from 42% to 60% in 21 min.
- Price per million tokens: Fable $8 in / $40 out, Opus $4 / $20.

### Head-to-head
| Test | Fable 5.2 | Opus 5.5 |
|---|---|---|
| Weapons (Fable medium vs Opus extra-high effort) | 3.5M tokens/weapon, 24 min, about $5.50 at API prices | 14.9M tokens/weapon, 33 min, about $7. Lower quality. |
| Building pass (both max effort) | about 4.7M tokens written, **half the steps**, about $500. Used 92% of the Fable week plus 49% of the normal week. | about 4.7M tokens, about $500. Used 19% of the week (different pieces, so not perfect). |
- **Effort matters a lot:** one Fable research run on max cost almost as much as five Opus research runs.

## Verdict
For models, outfits and effects, Fable's art skills are top tier. It can build a concept almost 1:1. Weak spots: each piece is slow and it burns the weekly limit fast.

## Resources
- [Blender with AI video](Ba0kl4rTOLo-ai-blender-mcp-world-models.md), [drawing effects video](7VQpF5ERE0M-ai-draws-vfx-in-photocraft.md)
- PhotoCraft: https://github.com/storytold/photocraft
