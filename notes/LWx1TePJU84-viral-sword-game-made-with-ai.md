# I made a viral Sword Roblox Game with Opus 5.5 (Pull Out the Sword devlog)

- **Video:** https://www.youtube.com/watch?v=LWx1TePJU84 (8:35)
- **Topics:** full AI game-dev pipeline overview: concept art, 3D models, animation, VFX, UI, SFX, music, code, marketing, results
- **Transcript:** [`transcripts/LWx1TePJU84.txt`](../transcripts/LWx1TePJU84.txt)
- **Game:** https://www.roblox.com/games/85283177571368

## Summary

One hobbyist tried to make a viral Roblox game **100% with AI**: models, animations, effects, menus, sounds, music and all the code. **Pull Out the Sword** is a sword-collecting and ranking game (grades inspired by One Piece and real samurai-era sword testers). It has swords growing from planted pedestals, duels, giant things to slice, 8 zones with towers, and a roguelike dungeon. The plan was drawn in August 2025 and shelved for a year until AI was good enough. The first playable test was Sept 16, and it **launched Oct 21, five weeks later**.

Tools (from the description): Claude Opus 5.5, ChatGPT, Tripo, Blender, Sonilo, YuE 2, Fish Audio (voice).

## Pipeline
### 0. One long prompt
The whole game started as one long design prompt. GPT built the first playable basics, then **Opus 5.5 took over every detail**. The creator's job was to play, say what feels wrong, and repeat, hundreds of times.

### 1. Concept art (most important step)
- GPT's image generator made all of it: map, zones, breakables, every weapon and armor, even menus.
- **Once you have a picture, the AI can copy the picture instead of guessing what's in your head.**
- **Tip:** ask for **one thing per picture on a plain white background** (the sword and the scabbard separately). That's what 3D tools read best.

### 2. 3D models (two kinds)
- **World** (map, zones, breakables, buildings): Claude in Blender **via code**. Breakables are pre-cut 4 ways and split along your slash; fight long enough and they shatter. Zones are built from pieces (mountain ring, road, tower, giant boss). The dungeon city uses a building kit with **a new layout every run**. See the [Blender video](Ba0kl4rTOLo-ai-blender-mcp-world-models.md).
- **Equippables** (swords, armor, pedestals): **Tripo** ("the best AI for 3D right now" in the creator's opinion). Connect Tripo to ChatGPT: "Turn all my concept art into 3D models." That gave **232 designs**.
  - Models arrive at random sizes and orientations with holes. **Claude fixed every one in Blender** (scale, holes, facing).
  - Armor is placed on the Roblox body part by part. The creator fit one side by hand and Claude mirrored the other.
  - Sword in hand, scabbard on hip.

### 3. Animations
- AI-made animations are still rough. Roblox Studio's video mocap was tried first and didn't work well.
- So: **bought Unreal sword animation packs** and Opus retargeted them onto the Roblox body (joints to the right parts, hands actually holding the sword). 8 weapon types. See the [sword animations video](X8L-mP92zcA-sword-animations-unreal-and-freemocap.md).

### 4. Effects
- Image-AI effect pictures looked generic. **What worked: Claude drawing them itself in a photo editor** (the creator says Photopea here; later videos use PhotoCraft/YorusPhoto). 4 layers: soft glow, outline, middle, bright core. The game stacks and colors them. See the [drawn VFX video](7VQpF5ERE0M-ai-draws-vfx-in-photocraft.md).

### 5. Menus
- Claude can't make pictures, so it **wrote a shopping list of images** (round gold medal, stone frame, treasure chest...). Pasted into ChatGPT, that gave **almost 800 images**, which Claude put in the game.
- Every window is placed, sized and **tested on computer, phone and controller** in Studio. See the [UI video](e3U3lJDftOQ-ai-game-ui-layers.md) for what the creator would change.

### 6. Sound effects
- Model APIs on fal with the Sonilo model. Prompt example: "anime strong sword attack swing". The first sound model was so bad every sound was thrown away. Almost 1,000 sounds generated, each under a penny. See the [SFX video](i-3U2GPSVVk-ai-game-sound-effects.md).

### 7. Music
- **ComfyUI** (free, runs AI locally) with the free **YuE 2** music model. Describe the style, it writes the sheet music, then plays it.
- **Problem:** it kept singing even when told "no singing". **Fix:** delete the singer from the sheet music, then run a **vocal remover** over the rest. (Song shown: "Welcome Back".)

### 8. Code
Claude wrote **118,000+ lines**: duels, towers, trading, world bosses, the roguelike dungeon and its city.

## Marketing
- Trailers, including one fully AI (a video model turned pictures into every shot).
- **Automated reels:** AI records gameplay, cuts it, writes captions, and posts 3–4 a day on TikTok, Instagram, YouTube and X.
- A Discord.

## Results (honest)
- About **63,000 video views**, about **1,100 game visits**, and not much money. "We didn't go viral."
- **Lesson:** AI is a tool; creativity decides success. A decent result for a first game.
