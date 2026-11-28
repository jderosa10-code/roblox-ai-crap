# 3D models & assets

Sources: [232 swords with Tripo](../notes/FA_d0M3-Onw-232-roblox-swords-with-tripo.md), [Fable 5.2](../notes/lnAsAGTUVdI-fable-5-2-for-roblox-and-aaa.md), [Blender MCP](../notes/Ba0kl4rTOLo-ai-blender-mcp-world-models.md), [viral sword game](../notes/LWx1TePJU84-viral-sword-game-made-with-ai.md), [stylized desert town](../notes/uwIY2SN4zoI-ai-stylized-3d-maps-desert-town.md), [mocap monster](../notes/4uufrxxUajs-ai-video-mocap-monster-animations.md), [Astra vs Fable](../notes/tbiq8r69Xm4-gpt-astra-vs-fable-for-gamedevs.md)

## Start with concept art
- Generate it with an image model. **The AI copies a picture far better than it guesses what's in your head.**
- **One object per image on a plain white background** (sword and scabbard separately). That's what 3D tools read best.
- Make a **design sheet** first (item, scabbard and stand together), then separate pictures. **Low poly, flat colors**, and one existing asset as the **style reference**.
- **Take the magic out:** no smoke, sparkles, auras, labels or measurements. Image-to-3D turns them into solid lumps. Do effects separately.
- For characters: **front, side and back in the same pose**.

## Two ways to get a model
| | **Code-built (Blender Python recipe)** | **Image-to-3D generator (Tripo etc.)** |
|---|---|---|
| How | AI writes a script and Blender builds it piece by piece (headless) | Give a picture, get a mesh (Tripo via ChatGPT, or Customuse with Tripo P2 / CR 1.2) |
| Best for | World pieces, building kits, stylized hero weapons, anything parametric or destructible | Lots of equippables fast (232 designs) |
| Quality | Best craft with Fable 5.2 (near 1:1 to concept) | "Looks like AI 3D up close"; needs cleanup |
| Cleanup | Rerun the recipe after fixing it | Have the AI fix **scale, holes and facing** in Blender for every model |

**Tell your AI:** "Build this concept as a model in Blender with Python, paint it with brush strokes and show it to me next to the concept."

## Stylized texturing: paint, don't generate
- The AI writes **every brush stroke as numbers** (start, length, angle, width, color) and a real brush engine (YorusPhoto/PhotoCraft) paints it. A katana is 2,000+ strokes; a wall 6,000+.
- No noise, no gradients, no generated textures.
- Watercolor rules: one color family per material, a flat base, and strokes only one step lighter or darker. See [maps guide](maps-and-environments.md).

## Outfits and armor on the Roblox body
- Each piece is attached to **one body part** so it moves with it. Hide the player's own clothes underneath.
- **Add depth** (coats stand off the body, collars lean out, skirts flare). Equal depth everywhere reads as a texture.
- Make one outfit carefully (about 2 h), then use it as the template (about 25 min each after).
- Fit one side by hand and let the AI mirror the other.

## Weapons
- Model plus skins plus moves (fire, reload, magazine drop) per weapon.
- Watch for orientation bugs (a backwards Tommy-gun drum).

## Roblox constraints
- 20,000 triangles per mesh, so split larger models (seams hidden).
- Front faces only, so check for inside-out faces.
- Make a low-graphics version of each piece for phones.
- Uploaded assets can be reused by anyone with the ID. Mind licenses (asset privacy).

## Tripo at scale (232 designs, 276 jobs)
- One-offs: the Tripo plugin in Codex/ChatGPT. **Default output can be 1.4M triangles**, far over Roblox's 20k-per-mesh limit.
- Batch: **Tripo CLI**, driven by your AI. Model **P2**, **face limit** (about 1,500 small sword, 3,500 katana, 6,000 armor), textures on, **FBX** out. **Dry run first** to see the price. Run 4 at a time and never pay twice for the same picture. Failed jobs refund.
- **Expect to fix every model:** all come out 1 m long, some lying down or backwards, with holes, sometimes extra parts.
- **One Blender cleanup script for all models:** stand up tip-first with the edge along the swing, scale to studs (katana 4, spear 6.5), mark grip and blade start (so only the blade cuts), fit scabbards, close holes, make color variants, render inventory card images, and pre-cut pedestals into growth stages.
- Import: Studio's **Import 3D** for a few, or upload by code for hundreds.
