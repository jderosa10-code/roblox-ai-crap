# Maps & environments

Sources: [Blender MCP world models](../notes/Ba0kl4rTOLo-ai-blender-mcp-world-models.md), [Fable 5.2 map](../notes/lnAsAGTUVdI-fable-5-2-for-roblox-and-aaa.md), [stylized desert town](../notes/uwIY2SN4zoI-ai-stylized-3d-maps-desert-town.md), [27-step realism](../notes/fE1D4aqGnn4-realistic-roblox-graphics-27-steps.md), [Astra vs Fable](../notes/tbiq8r69Xm4-gpt-astra-vs-fable-for-gamedevs.md)

## Process
1. **Concept art first.** Measure everything against it.
2. **Plan on a grid** (for example 8-stud squares). Mark spawns, lanes, contested zones and cover.
3. **Gray-box it and playtest with bots** before making anything pretty. Watch where bots crowd, time routes from each spawn, and check sightlines. Fix imbalances (one lane moved 2 squares fixed a 2-second advantage).
4. **Build from code ("recipes")** in Blender. Each piece is a small program that builds and paints itself and outputs a low-graphics version. When something's wrong, fix the recipe and rerun it.
5. **Buildings from a shared kit**, each with a job and a unique footprint (L, U, H, courtyard ring...).
6. **Dress rooms by purpose** in groups of 3–5 props, always with a clear run lane. Hide small props on low graphics for phones.
7. **Hide the map edge:** a perimeter wall, a painted skybox, painted backdrop cards, and moving sandstorm or fog cards.

## Blender + AI setup
- Use **Blender's official MCP** (Blender 5.1+). Drag the add-on in **twice** (repo, then install) and enable **Allow Online Access**. It runs arbitrary code, so save your work and use a VM or a clean machine if you can.
- **Talk to it for one-off models** (it screenshots Blender and self-corrects). **Use headless scripts for anything you'll rebuild.** Put every dimension as a variable at the top ("12 rows of seats" rebuilds in seconds).
- **Zones are kits.** Blender builds the pieces and game code places them (8 zones from 1,037 meshes).
- **Hero piece first:** perfect one wall at max effort, then rebuild the whole kit in its style.
- **Do the draft pass on low effort or a cheaper model**, and the final pass on the best one.
- **Every mistake becomes a rule in the script**, so you only fix it once.

## Practical rules
- Neighboring walls never share the same texture. Give each building its own shade.
- Keep pieces as closed solids if they'll be destructible.
- **Pre-cut destructibles:** cut every breakable 4 ways ahead of time (8 shards, cut faces filled). In game, pick the cut matching the swing direction. Runtime slicing is too heavy for Roblox.
- **Inside-out faces vanish** (Roblox draws front faces only), so check every export.
- **Z-fighting:** offset overlapping faces about 1/20 stud.
- Destruction model: a box map underneath with per-box health. Unsupported boxes fall, and the painted mesh is tied to its box.
- Skybox gotcha: Roblox flips two faces and rotates the top, so swap and rotate to avoid sliced clouds on the seams.
- Mesh limit is 20,000 triangles per mesh; split bigger meshes.
- Uploading at scale works (864 uploads, all approved).

## Which AI
- Fable 5.2 gave the most craft (every brick, arch and interior) but used a lot of weekly usage.
- GPT Astra 6.2 was fast and cheap for a base map but made errors it didn't fix (overlaps, clipping).
- Opus 5.5 is a solid fallback and finished passes when Fable's limit ran out.
