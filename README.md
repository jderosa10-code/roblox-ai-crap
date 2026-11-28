# Roblox dev knowledge base (from YorusDevs)

Notes on every video and Short from the [YorusDevs](https://www.youtube.com/@yorusdevs) channel: tips, tricks and step-by-step workflows for Roblox development (VFX, maps and modeling, animation, UI, sound and music, thumbnails, trailers, and using AI tools for each).

## Layout

| Path | What it is |
|---|---|
| `catalog/videos.md` | Every video (17 long-form, 90 Shorts) with links and progress checkboxes |
| `catalog/videos.json` | The same list as data |
| `transcripts/raw/` | Raw captions (`.json3`) and descriptions, as downloaded |
| `transcripts/<id>.txt` | Cleaned transcript, `[m:ss] text` |
| `notes/<id>-<slug>.md` | One note per video: summary, steps, settings, prompts, timestamps |
| `guides/<topic>.md` | Everything on a topic merged across videos (written once notes are done) |
| `tools/` | Scripts that fetch and clean transcripts |

## Start here: topic guides

| Guide | Covers |
|---|---|
| [Lighting & realism](guides/lighting-and-realism.md) | Realistic and stylized lighting checklists, Roblox lighting limits |
| [Maps & environments](guides/maps-and-environments.md) | Gray-boxing, bot playtests, code-built pieces, hiding map edges, destruction |
| [VFX](guides/vfx.md) | AI-drawn white-layer effects, Unreal Niagara bakes, flipbooks, anime style, timing |
| [Animation](guides/animation.md) | Retargeting Unreal animations, FreeMoCap, Roblox Prompt-to-Animation, NVIDIA Kimodo, AI-video mocap |
| [3D models & assets](guides/3d-models-and-assets.md) | Concept art tips, Blender code-built models vs image-to-3D, brush-stroke texturing, outfits |
| [Sound & music](guides/sound-and-music.md) | AI SFX via fal/Replicate APIs, cleanup, Roblox upload, local AI music |
| [Game UI](guides/game-ui.md) | Layered UI, 9-slice, timing tables, AI drawing vs image models |
| [Thumbnails & marketing](guides/thumbnails-and-marketing.md) | Screenshot-to-thumbnail, inpainting, Roblox thumbnail rules |
| [AI workflow & tools](guides/ai-workflow-and-tools.md) | MCP setups, tool list, model comparison, Roblox limits cheat sheet |

## Status

- [x] Catalog of all 107 videos
- [x] Transcripts + notes for **14 of 17 long-form videos**
- [ ] 3 long-form videos left: game trailers, game OST, 232 swords
- [x] Topic guides (9), updated as notes come in
- Shorts are out of scope (raw files from them are kept in `transcripts/raw/` but not written up)

## Getting the transcripts (run on your own computer)

1. Install yt-dlp. On Windows: `winget install yt-dlp.yt-dlp`, then open a new terminal. Elsewhere: `pip install -U yt-dlp`.
2. From the repo root, run `tools/fetch_transcripts.sh`. On Windows, run the `yt-dlp ...` command inside it on one line in PowerShell.
3. Commit and push `transcripts/raw/`.

After that, Claude runs `python3 tools/clean_subs.py`, then writes the notes and guides.
