# How Opus 5.5 drew every visual effect in my Roblox game

- **Video:** https://www.youtube.com/watch?v=7VQpF5ERE0M (5:01)
- **Topics:** VFX textures drawn by code, PhotoCraft MCP, white layers tinted in-game, flipbooks
- **Transcript:** [`transcripts/7VQpF5ERE0M.txt`](../transcripts/7VQpF5ERE0M.txt)

## Summary

About **500 effect textures** for Pull Out the Sword (slashes, explosions, auras, lightning), all **drawn by code** by Claude Opus 5.5 in an image editor. Nobody touched a brush. The video draws a new sword slash live.

## What you need
- YorusPhoto (the creator's fork) or **PhotoCraft** (free, open source). Photoshop works too but isn't needed.
- An AI that can run things on your PC (Claude or Codex).

## Steps

### 1. Why not an image generator?
It gives one flat picture: one shape, one color, stuck "like a sticker". **A good effect is layers, each with its own color and timing.** So don't ask your AI to imagine it; **ask it to draw it, shape by shape, with code.**

### 2. Connect your AI to the editor (MCP)
- PhotoCraft ships an MCP server ("basically a cable"). The AI can make layers, draw shapes, run filters, and **take a screenshot of what it just did**.
- **Tell your AI:** "Clone the PhotoCraft repo, build it, and connect to its MCP."

### 3. Drawing a slash live
- Prompt: "draw a sword slash in white on a dark canvas." It writes the outline as a **list of points** and the editor fills it.
- First try was a perfect moon or banana. The creator's rules for slashes:
  - **No symmetry.**
  - **Thick head, long thin tail.**
  - **Torn edges** that tear *along the flow* (its first tear cut square steps that looked like a bite).
  - **Little rips inside** so it feels fast.
- Layers: **rim, body, hot core, glow**, each separate.

### 4. Everything is white (the best trick)
- Draw every layer in **white** so the game can tint each layer separately: blue, fire, poison, void. **One drawing, every color.** One slash serves all 37 VFX packs in the game.
- **Tell your AI:** "Draw it in four white layers so the game can color them."

### 5. Make it move
- A slash is 16 pictures, not one. **Tell your AI:** "Make it a 4×4 flipbook." It grows in, lives, and breaks apart.
- First try had flat ends where the shape was cut off at the frame boundary. Fix: **taper both ends to a point on all 16 frames.**

### 6. Into the game
- **Tell your AI:** "Upload them and stack the layers on every slash." The game draws each layer on the swing, stacked, and plays the frames.
- Used for hits, smoke, ground marks, lightning and tornados.

## What it gets wrong
1. **No taste.** It'll say it's done. The creator's note on one ring: "this looks like Nintendo 64", and it redrew it.
2. **Squares.** If paint touches the image edge you see a box around the fire. Now it checks **every picture: nothing within 4 px of the edge.**
3. **Red.** Red drops on a red slash look like blood, and **on Roblox that can get your account a warning** (it happened to the creator). Now **red is only ever glow, flame or smoke.**

## Whole workflow
Connect the editor, have the AI draw in white layers one frame at a time, then flipbook and tint in game.
