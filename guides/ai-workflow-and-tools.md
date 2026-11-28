# AI workflow & tools

Patterns that show up across all the videos.

## How the creator works with AI
- **Give the AI one exact sentence per step.** Every video ends each step with "tell your AI: ...". Small, specific asks work better than "make it good".
- **Reference first:** concept art, or real tutorial videos the AI watches frame by frame. Then judge every result against the reference.
- **Make things re-runnable:** recipes, scripts and timing tables, so a fix is "change one thing and rerun", not starting over.
- **Verify with your eyes.** "All the checks passed, my eyes didn't." Overlay results on references and diff screenshots.
- **Expect retries.** Auras took 9 tries, the explosion 8, the side-swing camera 10. Describe what's wrong precisely.

## MCP connections used
- **Roblox Studio as MCP server** (Assistant → Manage MCP Servers → Enable Studio as MCP server).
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
| ambientCG / Poly Haven | CC0 PBR scans | https://ambientcg.com, https://polyhaven.com |

## Models (the creator's experience, Nov 2026)
- **Claude Fable 5.2:** best quality for maps, weapons, VFX and UI, but heavy on the weekly limit.
- **Claude Opus 5.5:** a good fallback that finishes passes when Fable's limit runs out.
- **GPT Astra 6.2:** fast and cheap for base maps, weak on fine craft and VFX, and may not report blockers.

## Roblox limits cheat sheet
- Mesh: 20,000 triangles max, so split bigger meshes.
- Textures: 1024 px max.
- Particle `Size` is half the visual width.
- Reflections show the sky only. No bounce light, contact shadows or volumetrics.
- DepthOfField only renders on high graphics.
- Text is sized by line height.
- Skybox: two faces are flipped and the top is rotated.
- Uploaded assets can be reused by anyone with the ID. Use asset privacy for licensed content.
