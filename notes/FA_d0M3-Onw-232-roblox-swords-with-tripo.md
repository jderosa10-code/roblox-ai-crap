# How I made 232 Roblox Swords with AI (full workflow)

- **Video:** https://www.youtube.com/watch?v=FA_d0M3-Onw (5:57)
- **Topics:** image-to-3D with Tripo, batch generation via CLI, face limits for Roblox, automated Blender cleanup, weapon metadata, armor fitting
- **Transcript:** [`transcripts/FA_d0M3-Onw.txt`](../transcripts/FA_d0M3-Onw.txt)

## Summary

All **232** swords, pedestals and scabbards in Pull Out the Sword came from: **ChatGPT pictures → Tripo (image-to-3D) → Claude fixes them in Blender via script → Roblox Studio**. That took 276 Tripo jobs in total. Tripo gives new accounts free credits to try it.

## Steps

### 1. The picture (most important step)
- "A 3D AI copies your picture. It can't read your mind. If your picture is mid, your model is mid."
- First make a **design sheet** per item (sword, scabbard and stand together) to pick the look. Prompt elements: **low poly, flat colors, plain white background, plus one of your existing swords as the style reference** so everything matches.
- Then **each piece gets its own picture** on plain white: sword alone, scabbard alone, pedestal alone.
- **Take the magic out:** no smoke, sparkles or glowing aura, because the 3D AI turns them into solid lumps. Effects get their own pictures later. Cut out labels and measurements. The pedestal stays empty, since the sword is placed on it in game.

### 2. Picture to 3D with Tripo
**Easy way (one-offs):** ChatGPT app → Codex → Plugins → install **Tripo 3D**, add a picture, ask for a model. It plans, shows the cost (30 credits) and waits for your yes.
- **But:** it came out at **1.4 million triangles**. Roblox allows **20,000 per mesh**. Fine for a render, too heavy for a game.

**Batch way (what the game used): Tripo's CLI**
- **Tell your AI:** "Install Tripo's command-line tool and log me in." The browser opens and you click approve. **Never paste your API key into a chat.**
- Then just tell it which pictures to convert. The settings it used:
  - Model **P2** (made for game assets with clean shapes)
  - A **face limit**: about **1,500** faces for a small sword, **3,500** for a katana, **6,000** for armor
  - **Textures on**
  - **FBX** output (Roblox can read it)
- **Pro tip: do a dry run first.** It checks everything and shows the price without spending.
- The katana took 80 s and 120 credits, giving **3,000 triangles**, game-ready. **Failed jobs refund credits.**
- For the whole game: give Claude a folder of pictures. It ran **4 at a time** and **never paid twice for the same one**.

### 3. What you get (never ready to use)
- **Everything comes out the same size (1 m long)**, whether dagger or hammer.
- Some lying down, some facing the wrong way.
- **Holes** you can see through in game.
- An extra scabbard on one greatsword that wasn't asked for.
- The game doesn't know where the hand goes or which part is the blade.

### 4. Claude fixes them in Blender (one script for all)
A Python script runs Blender **headless** and, per model:
- **Stands every sword up, tip up, sharp edge facing the swing direction.**
- **Scales it to real size in studs** (katana is **4 studs**, spear **6.5 studs**).
- **Marks the grip point and where the blade starts**, so in game only the blade cuts.
- Fits the scabbard around the blade.
- **Closes visible holes.**
- Paints a **black variant** of the blade.
- **Renders the in-game card image** straight from the model.
- **Cuts pedestals into stages** so they grow out of the ground in game.
- One script for every model, so changes mean rerunning it.

### 5. Armor (needs a human eye)
Claude places every piece on the Roblox body, but auto-fitting gave a helmet on the foot ("zero drip"). **Fit one side by hand in Blender, and Claude mirrors it** to the other. Then the sword goes in the hand and the scabbard on the hip.

### Last step: Roblox Studio
- Simple: **Import 3D** and pick the file.
- For hundreds: Claude **uploads with code** and loads them into Studio.

## Whole workflow
A picture, Tripo, Blender, Studio.

## Resources
- Tripo: https://www.tripo3d.ai
