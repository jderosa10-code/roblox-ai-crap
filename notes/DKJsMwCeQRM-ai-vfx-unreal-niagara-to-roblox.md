# Best AI method for VISUAL EFFECTS for Roblox (Unreal Niagara → flipbooks)

- **Video:** https://www.youtube.com/watch?v=DKJsMwCeQRM (9:09)
- **Topics:** VFX, Unreal Engine Niagara, flipbooks, ParticleEmitter, anime-style effects, 3D wave effects, sword trails
- **Transcript:** [`transcripts/DKJsMwCeQRM.txt`](../transcripts/DKJsMwCeQRM.txt)

## Summary

Roblox can't run Unreal's Niagara effects system, but it can play pictures. So the AI builds each effect in Niagara, films it frame by frame, packs the frames into flipbook sheets, and Roblox plays them on a ParticleEmitter. The result was **209 effects in one day**: explosions, auras, power-ups, ice vortex, fireball, wind, impacts, heals, cloaks, stuns, fire, ice, poison, and every gunshot.

## The pipeline
1. A real video as the reference.
2. The AI watches it and builds the effect in Unreal.
3. You correct it until it looks right.
4. The AI films every frame, packs the frames into flipbook sheets, and Roblox plays them.

**Tell your AI:** "Make this effect in Unreal's Niagara, then bake it into flipbook frames for Roblox."

## Steps

### 1. Setup
- The AI makes a dedicated Unreal project with its own tool that plays the effect, freezes time, and captures every frame.
- **Gotcha:** Unreal's Python can't build Niagara effects directly. The AI found Unreal's converter for the old effect system (Cascade) and builds every effect through that.
- Runs headless: Unreal opens, builds, films and closes in **about 30 s**. Every take is kept so you can go back.
- **Tell your AI:** "Set up an Unreal project with a tool that films a Niagara effect frame by frame."

### 2. A real video as the reference
- References used: SoftTofuVFX and CGHow (Unreal), Xander22 (Roblox Studio). YouTube tutorials are a guide, and your AI can learn from them like you do.
- The AI looks at the video **every 0.1 s** and writes down everything it sees.
- Frame the request as "this is a chance to reach the quality of the videos", not "copy what we had".
- **Tell your AI:** "Watch this video frame by frame and write down everything you see."

### 3. The anime look
- Every particle uses the same material and draws **flat colors**: **3 tones lit from one side**, like a cartoon.
- Color ramp: white/yellow core, red/orange outside, cooling to almost black.
- The outline is lumpy and **holes eat into it** so it breaks apart like clouds.
- **Light is full from the very first frame, then it cuts and never fades.** That's what makes it hit hard.
- It's really 3D (lobes, domes, petals flying); the camera just flattens it. The ice dome isn't a sphere but a flat picture that draws a ball on itself.
- **Tell your AI:** "Use flat anime colors, light that cuts off instead of fading, and keep everything moving."

### 4. The black-and-white trick (clean transparency)
- A camera can't capture transparency, so the AI films every frame **twice, on black and on white**.
  - On black, dark streaks disappear. On white, soft glow disappears.
  - **The difference between the two images is the pixel's alpha.** That gives a perfect cutout on any background.
- **Tell your AI:** "Film every frame on black and on white and cut it out from where they differ."

### 5. Into Roblox
- **16 frames per sheet, 4×4 grid.** Roblox flips through them on a particle (ParticleEmitter FlipbookLayout).
- Longer effects chain sheets: the explosion is **48 frames, so 3 sheets** one after another.
- **Tell your AI:** "Pack the frames into flipbook sheets and play them on a particle in Roblox."

## The waves (3D, not Niagara)
- A wave as one flat picture was a thin line from behind. Fix: **every piece swaps to a new shape every few frames**. It flashes rather than bounces.
- Sub-effects sell the 3D: shock rings, dust, wind lines, sparks.
- Head of the wave: **six glass shields built in 3D** by a Blender script, shaped like an arrowhead, with a white-hot ball behind and a glowing source at the hands so it never starts with a flat end.
- Textures painted with brush strokes in YorusPhoto.
- Ice wave: a crystal in its head that freezes the floor and leaves mist.
- **Tell your AI:** "Make every piece flash, add sub-effects around it, and build a 3D shield for its head."

## Sword swing
- The blade's **tip and guard are traced** through the swing, and the slash is laid between them so it always rides the blade. It's re-laid every frame (fixed three gaps).
- **Tell your AI:** "Trace the blade's tip and guard and lay the slash between them."

## Timing
- 16 frames played at **20–30 fps**.
- **Loops:** blend the last frames into the first so there's no jump.
- **One-shots:** start on the **second** frame, because frame 1 is warm-up leftovers ("a full explosion before the explosion").
- The aura's edge is new every frame, which is why it crackles.

## What the AI got wrong
- **Aura edge took 9 tries.** It came out spiky, then like noise/static/sound waves, then lines too thin, then a too-literal copy of a reference picture.
- **Roblox particle size is half its width.** The aura was twice as big as the AI thought and its feet were under the floor.
- Sword slash had gaps from the blade, needing three fixes.
- Wind looked like a gun sight from behind and the blow looked like a paw. Fixed on the third try.
- Unreal left a crash window open every time it closed, until the AI learned to clean up after itself.

## Cost
- Started on Opus 5.5 (Fable week ran out), then Fable 5.2 took over.
- About 30 s per bake. Most effects took 1–2 tries; the explosion took 8.
- The Fable weekly limit went from 78% to 97% that day, and not only for effects.
- Verdict: looks like a real game. It still takes corrections, but fewer, and every fix is one message.

## Resources
- References: [SoftTofuVFX](https://www.youtube.com/watch?v=ZbHnt7-yidE), [CGHow](https://www.youtube.com/shorts/Ovjz5IdQN40), [Xander22](https://www.youtube.com/watch?v=ImkNgUl3vE8)
- [YorusPhoto video](u5ig8f1Nzyg-yorusphoto-thumbnails-flipbooks-ui.md)
