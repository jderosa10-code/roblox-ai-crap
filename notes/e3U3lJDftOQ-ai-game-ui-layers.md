# Fable 5.2 Is CRAZY for Game UI (layered UI with AI)

- **Video:** https://www.youtube.com/watch?v=e3U3lJDftOQ (10:07)
- **Topics:** game UI/UX design, layered UI art, 9-slice, tweening and timings, image-model prompting
- **Transcript:** [`transcripts/e3U3lJDftOQ.txt`](../transcripts/e3U3lJDftOQ.txt)

## Summary

A post-mortem of the UI in the creator's first game, **Pull Out the Sword**, then two better AI methods used for **Find the Exit**, and how the two were combined.

## The first try (Pull Out the Sword)
- GPT's image model made every frame, button, icon and card from prompts Claude wrote. That was 41 rounds, about 900 pictures, about 800 used. **The only style guide was one screenshot.**
- Claude Opus 5.5 cut them up and built every window in code (pop in/out, button bounce, spinning glow and sliding shine on rare cards).

### Six problems
1. **Every piece was one finished picture** (color, shine and outline baked together). Code can only move, fade or scale it, so it feels static.
2. **Shine was painted on.** The prompt literally asked for hand-painted highlights. "We asked for stickers, we got stickers."
3. **The image model decided the shapes**, so every window got sized to whatever came out.
4. **The frame ate the window.** Almost half of every window was frame and title.
5. **Too much on screen.** The left side grew from 7 to 10 buttons, plus badges and a key on every icon ("bro built a TV remote").
6. **Every number was a guess.** Three button types, three different bounces, all picked by feel.

## Advice: research a game you like first
Study and write down its menus: **timings, sizes, transitions, effects**. How long a window takes to open, how big buttons and text are, what happens on hover, press and buy, and how selection is shown. Give that to your AI.

## The new UI's logic (fixes for each problem)
1. **Nothing is one picture.** A card is **10 stacked layers**: outer glow, dark glass, color, folds, edge light, glow behind the item, the item, a tiny reflection, the outline, and a gold underline. Each can animate: the glow breathes, a light runs around the edge, a shine slides across.
2. **Layers are drawn in white and the game tints them.** One picture works in every color, and the light is real light.
3. **Frames are small stretchable pictures (9-slice).** Corners stay whole and only the middle stretches, so one frame fits every window size.
4. **No heavy frame.** Menus take the whole screen over the **blurred game**, so it's almost all content.
5. **Every move has a number**, from one shared timing table:
   - Hover scales to **1.04**, press to **0.98**.
   - A window opens in **0.3 s**, with cards appearing one after another.
6. **Selection means more light, never more color.**
7. **Only what you need on screen.** The HUD is thin light shapes on see-through dark.
- **Tell your AI:** "Build every piece from layers, not one picture. Keep the light on its own layer so it can move. Give every button a hover and a pressed pose. Open every window in steps and use one table of timings for everything."

## Method 1: the AI draws every piece (Fable 5.2 in YorusPhoto)
- First a picture of the whole screen over the concept art in 4 styles. The creator picked **fantasy minimalist**.
- Fable drew every shape, fill and glow as its own layer. All 4 styles took under 1 h, and menus were moving under 2 h from the first message. **334 pieces**, and every frame knows where it may stretch.
- Effects are **6 white pictures per style plus a timing table**. Roblox can only **move, fade, tint and clip** an image, so that's exactly what it plays.
- Item icons: the AI drew simple flat shapes, then each became an image request and GPT's image model painted the final icon.
- **Tip:** "As you build, write every picture I'll need or that I missed as a prompt in a text file." Then feed the file to an image model.
- **Tell your AI:** "Draw every piece of my UI as layers and measure where each frame can stretch."

### Bugs found by eye ("all the checks passed, my eyes didn't")
- **Dark strip down every card:** Roblox was only stretching part of each picture across the middle. Fix: **cut every glass layer into 9 pieces** (proper 9-slice). No new pictures needed.
- **Text a sixth too small:** **Roblox measures text by its line height while the design measured by the letter.** Titles had also lost their letter spacing.
- **Tell your AI:** "Put my design and the game screenshot side by side and find every difference."

### 3D tilting cards
Roblox menus are flat, so the game lifts the hovered card onto an **invisible panel right in front of the camera** and tilts that panel toward the pointer. (The first try tilted everything inside the card but not the card.)

### In-game features shown
Lobby, shop, buy confirmation (then gold goes down), equipment, upgrades, store, settings. HUD with health, stamina, items and lighter. Down state with teammate revive or auto-revive. **On phones every key becomes a tappable button.**

## Method 2: the image model makes every layer (GPT image model via Codex)
- Claude wrote **370 prompts**: one per layer, plus one for how each moves.
- Order: a **key picture of the whole piece first**, then **solid parts on a clear background**, then **light on pure black** so the game can tint it.
- The layers came back aligned with the key picture within a few pixels. One generated frame stretched into every glass button, tile, row and panel.
- GIFs couldn't be made by the image tool there, so Codex wrote code that builds them frame by frame from its own pictures.
- **Tell your AI:** "Write me prompts that split every piece of my UI into layers. A key picture first, the solid parts on clear, the light on black. Then line them up."

## Comparison
| | Method 1 (AI draws) | Method 2 (image model) |
|---|---|---|
| Outlines and symbols | **Sharpest**, hairline outlines | Fat neon outlines, empty diamonds almost vanish, small symbols fade |
| Glass | Shine pokes out of rounded corners | **Nicer**: soft painted streaks, color only in corners, shine stays inside |

**Final:** combine both. Draw the sharp parts and generate the glass, then improve the icons. Whichever you use: research a game you like, build in layers, and give every move a number.

## Resources
- PhotoCraft (open source; YorusPhoto is the creator's fork): https://github.com/storytold/photocraft
- YorusPhoto has since been released; see [the YorusPhoto video](u5ig8f1Nzyg-yorusphoto-thumbnails-flipbooks-ui.md).
