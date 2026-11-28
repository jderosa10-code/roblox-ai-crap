# Make the best AI stylized 3D MAPS for Roblox (desert town FPS map)

- **Video:** https://www.youtube.com/watch?v=uwIY2SN4zoI (10:27)
- **Topics:** map design, level blockout, playtesting with bots, procedural modeling in Blender, stylized texturing, skyboxes, destruction
- **Transcript:** [`transcripts/uwIY2SN4zoI.txt`](../transcripts/uwIY2SN4zoI.txt)

## Summary

This is the first map of an untitled FPS: an anime-watercolor desert town with 15 buildings, fully furnished interiors, and every wall destructible. **No 3D models were AI-generated.** Every model was built by code in Blender, and every texture was painted stroke by stroke. Numbers: 183 piece recipes, 5,946 pieces, about 2 million triangles built in 7 seconds, and 864 uploads to Roblox, all approved.

## Workflow

### 1. Concept art first
One AI-generated concept image (anime, soft watercolor desert town). Everything afterwards gets measured against it.

### 2. Plan the map on a grid, then test it as gray boxes with bots
- Grid: each square is **8 studs**, map is **40 × 32 squares**.
- Layout: 15 buildings, 2 spawn yards, streets, and 3 contested areas (the dogleg, the well square, the cistern). 51 covered cover spots.
- Build it as **plain gray boxes** and let **24 bots** play it.
  - First match: all bots ran down the same street, so add lanes.
  - Time every route and check every long sightline. One team reached the middle **2 s faster**, so one of their lanes moved two squares over.
- **Tell your AI:** "Plan the map on a grid, build it as plain boxes, and test it with bots before you make anything nice."

### 3. Every piece is a "recipe"
- A recipe is a small program. One part builds the shape in Blender, the other part paints it.
- Running one takes 2–4 minutes and outputs the shape, the painting, and a **lighter low-graphics version**.
- If something looks off, the AI fixes the recipe and reruns it.
- Every piece is a **closed solid**, so it can break later.
- **Tell your AI:** "Make every piece a recipe that builds and paints itself so you can fix it and run it again."

### 4. Buildings
- A building is also a recipe that places kit pieces on the grid, story by story.
- The AI researched how pro anime games build towns, inside and out, since this is an FPS and you enter every room.
- Every building has a **job** (potter, spice hall, tea house, bath house, dye works, oil press) and a **different footprint** (L, U, H, ring around a courtyard, broken corner).
- Two realism rules: **turquoise stays at the bottom**, and **two neighboring walls never use the same picture**.
- Three passes: a first try, a max-effort pass, then a pass to match the concept art.
- **Tell your AI:** "Give every building a job and its own shape, and build them all from the same kit on the grid."

### 5. The look: anime watercolor rules
The AI measured the concept art's colors and wrote down rules:
1. Every material gets **one color family**. Walls are peach, apricot, salmon pink and pale orange.
2. Every wall starts as **one flat color**.
3. On top go a few long white strokes, soft at both ends, all **leaning up-right**. **Every stroke is only one small step lighter or darker** than the paint under it, never a big jump. That's what makes it look painted. Every wall gets its own mix so a street reads as one painting.
4. Turquoise goes mostly in **one band at the bottom of the ground floor**.
5. **Never paint shadows**, since the game's sun makes them. Where light can't reach (under ledges), paint a touch of **lavender, never gray**.
- Two glazes over every wall: a pale one only on protruding edges (catching light) and a dark one only in corners and cracks.

In-game lighting matched to the art:
- Outdoor shade is lavender-blue, under-roof shade is warm lavender.
- The sun is a bit dimmer than normal so bright walls don't blow out to white.
- Lighting set to realistic so every lamp casts real shadows.
- **Everything matte, zero shine.** Shine is what makes things look like plastic.
- Render details: working lamps, sunbeams through windows, dust at the base of walls.
- **The test:** put a piece next to the concept art. Does it look like the same artist painted both on the same day?
- **Tell your AI:** "Give every material one color family, a flat color, then a few soft strokes, each one step lighter or darker. No painted shadows, lavender instead of gray, and everything matte."

### 6. Brushing (texture painting)
- Done in **YorusPhoto** (the creator's fork of PhotoCraft). The AI writes every stroke as numbers (start, length, angle, width, color), and a brush engine paints it like a real flat brush with random bristle strands.
- One wall can take **6,000+ strokes**.
- Failures along the way: strokes in every direction, camouflage patterns, bricked-up windows, and brick chips that looked like burgers and then sweets.
- **Tell your AI:** "Write every stroke as numbers and let a real brush engine paint them. No noise, no gradients, no generated textures."

### 7. Decorations
- Dress every room by what it's for: spice hall gets stalls, sacks and scales; weaver gets looms; dye works gets vats. Every room gets a rug, a lantern, and **small groups of 3–5 things**, always with a **clear lane** to run through.
- Streets: fill empty cover spots with stalls, crates, carts and barrels. Stalls around the well all face it, turning the square into a market.
- Fairness: anything you can hide behind is the same for everyone. Small props (jars, cushions) disappear on low graphics so phones stay smooth.
- **Tell your AI:** "Dress every room by what it's for in small groups and always keep a lane clear."

### 8. Hiding the edge of the map
- From a roof you could see empty gray, so add:
  1. A wall around the whole town.
  2. A **painted sky** as one big picture, cut into 6 cube faces. **Gotcha:** in Roblox, clouds on the edges got sliced because Roblox flips two faces and rotates the top. Swap those faces and rotate it back to make it seamless.
  3. **12 painted backdrops** behind the wall (far towns, a hilltop fortress, hills) like flat theater sets.
  4. A **sandstorm**: rows of painted sand sliding in front of the empty space, with dust puffs.
- **Tell your AI:** "Hide the end of your map: a wall, a painted sky, painted backgrounds and a sandstorm in front of the empty space."

### 9. Destruction
- Under the paint is a **box map**. Every wall, column, floor and stair is a box with its own health.
- Rockets damage everything nearby. At 0 health a box is removed, and anything no longer supported falls.
- Every painted piece is tied to its box, so the paint breaks with it.

## Notes
- The Fable 5.2 weekly limit ran out halfway through the max pass, and Opus 5.5 finished it.
- Still to do: moving water and night.
