# AI workflow & tools

Patterns that show up across all the videos.

## How the creator works with AI
- **Give the AI one exact sentence per step.** Every video ends each step with "tell your AI: ...". Small, specific asks work better than "make it good".
- **Reference first:** concept art, or real tutorial videos the AI watches frame by frame. Then judge every result against the reference.
- **Make things re-runnable:** recipes, scripts and timing tables, so a fix is "change one thing and rerun", not starting over.
- **Verify with your eyes.** "All the checks passed, my eyes didn't." Overlay results on references and diff screenshots.
- **Expect retries.** Auras took 9 tries, the explosion 8, the side-swing camera 10. Describe what's wrong precisely.
- **Turn every fix into a rule in a script** so it never has to be fixed twice.
- **Your job is director:** play it, say what feels wrong, repeat. The AI has no taste or ears; you supply both.
- **Run sessions in parallel** (weapons, outfits, effects) when the plan allows.
- **Cheap draft pass, expensive final pass.**
- **API keys live in environment variables, never in chat.** Have scripts show the price before spending.

## MCP connections used
- **Roblox Studio as MCP server** (Assistant → Manage MCP Servers → Enable Studio as MCP server).
- **Blender official MCP** (Blender 5.1+, https://www.blender.org/lab/mcp-server/). Drag the add-on in twice and enable Allow Online Access. It runs arbitrary code, so save your work first.
- **PhotoCraft MCP** ("Clone the PhotoCraft repo, build it, and connect to its MCP").
- **YorusPhoto MCP** (image editing, thumbnails, flipbooks, UI layers).
- **Kling plugin for Claude Code** (`/mcp`, sign in with your Kling account).
- **Customuse MCP** (concept art, 3D models, rigging; sponsor).
- Blender and Unreal, driven by AI-written Python scripts.

## Tools mentioned
| Tool | Use | Link |
|---|---|---|
| YorusPhoto | Free image editor with AI panels and MCP (Windows) | https://github.com/yorusd1/yorusphoto |
| PhotoCraft | Open-source editor YorusPhoto is based on | https://github.com/storytold/photocraft |
| Replicate | Nano Banana 2.1 images, Crystal Upscale | https://replicate.com |
| NVIDIA Kimodo | Free local text-to-motion | https://github.com/nv-tlabs/kimodo |
| FreeMoCap | Free mocap from normal cameras | https://github.com/freemocap/freemocap |
| Kling | AI video (about $0.10–0.13/s) | https://github.com/klingai-tech/claude-plugin |
| fal.ai | 1,000+ model APIs (Sonilo SFX) | https://fal.ai |
| Tripo | Image-to-3D for equippables | (via ChatGPT or Customuse) |
| FreeMoCap installer | Motion capture app | https://freemocap.org |
| Fab | Unreal animation packs (check the license) | fab.com |
| ComfyUI + YuE 2 | Free local music generation | https://www.comfy.org/download, https://github.com/multimodal-art-projection/YuE |
| Tripo CLI / Codex plugin | Batch image-to-3D | https://www.tripo3d.ai |
| Seedance 2.5 | AI video from animatic plus pictures | on BytePlus, fal, Replicate |
| FilmCraft | Free open-source video editor the AI can drive | https://github.com/storytold/filmcraft |
| OBS | Recording (the AI can configure it) | https://obsproject.com |
| Blender MCP | AI drives Blender | https://www.blender.org/lab/mcp-server/ |
| ambientCG / Poly Haven | CC0 PBR scans | https://ambientcg.com, https://polyhaven.com |

## Models (the creator's experience, Nov 2026)
- **Claude Fable 5.2:** best quality for anything visual (maps, weapons, outfits, VFX, UI). Has its **own weekly limit** on the creator's $200 plan, and burns it fast (one weapon is 1–3%). API price $8 in / $40 out per million tokens.
- **Claude Opus 5.5:** use for code, research and reading. It doesn't count against the Fable limit. Half Fable's per-token price but used about 4× the tokens per weapon in the creator's test, so the cost per weapon came out similar. It also wrote all 118k lines of the first game.
- **Effort level matters a lot:** one Fable max-effort research run cost about as much as five Opus runs.
- **GPT Astra 6.2:** fast and cheap for base maps, weak on fine craft and VFX, and may not report blockers.

## Roblox limits cheat sheet
- Mesh: 20,000 triangles max, so split bigger meshes.
- Textures: 1024 px max.
- Particle `Size` is half the visual width.
- Reflections show the sky only. No bounce light, contact shadows or volumetrics.
- DepthOfField only renders on high graphics.
- Text is sized by line height.
- Skybox: two faces are flipped and the top is rotated.
- Front faces only: inside-out faces vanish. Overlapping faces flicker (offset about 1/20 stud).
- Red droplet VFX can read as blood and get your account a warning.
- Uploaded audio must pass moderation before it plays. Audio files must be under 20 MB and under 7 min; 2,000 uploads per 30 days if ID-verified, otherwise 100.
- Game-page videos: 3 uploads per month (rejections count), no voiceover, lyrics or ad-like text.
- Uploaded assets can be reused by anyone with the ID. Use asset privacy for licensed content.
