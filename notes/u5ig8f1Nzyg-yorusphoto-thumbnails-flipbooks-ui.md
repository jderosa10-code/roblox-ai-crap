# Make Viral Roblox Thumbnails With AI (YorusPhoto release)

- **Video:** https://www.youtube.com/watch?v=u5ig8f1Nzyg (12:08)
- **Topics:** thumbnails, AI image editing (inpainting), upscaling, VFX flipbooks, game UI layers, MCP automation
- **Transcript:** [`transcripts/u5ig8f1Nzyg.txt`](../transcripts/u5ig8f1Nzyg.txt)

## Summary

The release of **YorusPhoto**, the creator's free, open-source fork of the PhotoCraft image editor (Windows only). It has layers, masks and selections, opens PSDs, and includes two built-in AI panels. The video uses it for thumbnails, flipbook VFX and game UI, and shows that an AI agent can drive it over MCP.

## Setup
- GitHub → Releases → download the zip under Assets → extract → run "start YorusPhoto". Nothing to install.
- **Tell your AI:** "Download the latest YorusPhoto release from GitHub and set it up for me."

### Connecting AI: two ways (you can use both)
1. **Codex with your ChatGPT plan.** Makes images and GIFs from plan usage, no API key needed.
   - If you already use Codex on the PC, YorusPhoto shows you as signed in on first launch. It runs the official Codex, which keeps one sign-in per computer, so **signing out in YorusPhoto signs you out of Codex on that PC too.**
   - About 6–7 images used about 1% of the creator's week.
2. **Replicate API key.** Gives Nano Banana 2.1 (Google's image model, used for thumbnails) and Crystal Upscale.
   - replicate.com → account → API tokens → create one (name it "YorusPhoto"). Some models are free briefly, then you need billing or prepaid credit. Nano Banana costs a few cents per image.
   - In YorusPhoto: wand icon (Yorus AI) → API keys → paste next to Replicate → save. It's stored in **Windows Credential Manager**, not in a file.
   - **Treat the token like a password.** Never show it on screen, and if it leaks, disable it and make a new one.
   - **Tell your AI:** "Walk me through making a Replicate API token for YorusPhoto and where to paste it."

## Roblox thumbnails
### Settings that matter (Nano Banana 2.1 panel)
- **Resolution:** 1K / 2K / 4K. More pixels means more detail, more time and more cost. **2K is plenty** for thumbnails (comes back about 2,700 px wide).
- **Aspect ratio:** **Auto** keeps your selection's shape (safe). If you pick one, draw your selection in that same shape or the result gets stretched.
- **Generate into new canvas:** puts the result in its own file.
- **Reference pictures:** up to **13** (for example your character, to keep them on-model).

### Screenshot → thumbnail
- Studio screenshot → open → Select All → prompt: *"Turn this into a viral Roblox thumbnail. A scared face, glow, motion and more contrast, and keep his hair."* Takes about 20 s. The result lands on its own layer over the original.

### Change just one part (inpainting)
- Select an area and only that part changes. Examples:
  - The R15 elbow's notched broken blocks became "one clean arm".
  - Added a brass lighter with flame in the hand.
  - Removed a camera that Nano Banana had put on a tree.
  - Face changed to "terrified".
  - Added red eyes in a dark tunnel.
- **Feather the selection about 20 px first** so edges blend.
- For small edits, **untick "Grow canvas to fit"** (on by default). Otherwise a 1080p screenshot can come out 12,800 px wide.
- **Tell your AI:** "Select his elbow, fix it into one clean arm and keep the canvas the same size."

### Upscale
- Crystal Upscale (on Replicate) works 2× to 8× and adds sharp detail without changing the picture.

### Anime style
- Just saying "anime style" only sharpens the render. Spell it out: *"2D anime key visual, hand-drawn cel animation, flat colors, ink outlines, must not look like a 3D render."* Then it redraws while keeping Roblox shapes.

### Logo and Roblox rules
- **Don't let AI draw your title on every thumbnail**, or you'll get a different logo each time. Make the logo once and place it as its own layer in the same spot.
- Put the logo **at the top**, because the bottom of a thumbnail can be covered by the player count.
- Export **1920×1080 (16:9)**.
- Upload **several (up to 10)**. With 2+ Roblox A/B tests them and shows the winner more.
- **Roblox rule:** don't show gameplay or UI that isn't really in your game.
- **Tell your AI:** "Make three anime versions of this shot and put my logo on top as its own layer."

## VFX flipbooks
- Codex can make GIFs: images tab → tick **animation** and **transparent** → **16 frames** → describe the effect (fire burst, sword slash, exit portal). Frames come in as layers in about 1 min.
  - The creator's account never got a real GIF back. Codex drew one sheet and YorusPhoto cut it into frames, with the same result.
- The animation preview shows the GIF plus the flipbook sheet it will make.
- **Gotcha:** the first sword slash was full of gray smoke with square edges, and in Roblox you'd see every square. The one-line fix: **"no smoke, no haze, and nothing touching the frame's edges."**
- Choose **Roblox 4×4** → make flipbook sheet (16 frames, one image). In Studio put it on a ParticleEmitter and set **FlipbookLayout = Grid4x4**.
- Tip: close finished documents. 30 open docs including 8K sheets crashed the GPU.
- **Tell your AI:** "Make a looping fire burst GIF with a transparent background, then turn it into a 4×4 Roblox flipbook."

## Game UI
- Treat the concept art as the player's screen. In Codex's images tab, **attach up to 4 UI concept images** so everything matches.
- **One selection per piece:** health/stamina bars, location, gems, lighter with fuel, hotbar, key prompts. Each lands as its own transparent layer.
- If a piece is small, ask for it "filling most of the frame, as big as in your concept".
- Animate pieces with the GIF button (bars pulse, lighter flickers, hotbar glints).
  - Most came back on a white haze. Fix: **Remove Background on each frame** (built-in, no AI).
  - **Don't animate text**: it comes back hand-drawn-looking and white turns gray. Animate objects instead.
- Other screens: tunnel prompt, new item found, a dialogue with choices, an equipment screen (Gaussian blur plus a brightness layer behind it), a pause menu.
- **Check every fix against the original.** One fix cut the top off the pause menu.
- **Tell your AI:** "Here's my game's UI style. Treat this screenshot as the player's screen. Add the HUD, then make the dialogue, equipment and pause screens over it, each piece on its own layer."

## MCP: let your AI drive it
- YorusPhoto ships an **MCP server**, so Claude or Codex can open, select, generate and export. The video's examples were made that way.
- **Tell your AI:** "Here's YorusPhoto's MCP config. Connect to it and make me a thumbnail from this screenshot."

## Resources
- YorusPhoto: https://github.com/yorusd1/yorusphoto
- Replicate: https://replicate.com
