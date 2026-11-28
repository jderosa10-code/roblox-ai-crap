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

## Status

- [x] Catalog of all 107 videos
- [ ] Transcripts: **blocked in the cloud.** YouTube blocks cloud servers ("confirm you're not a bot"), so captions have to be downloaded from a home computer. See below.
- [ ] Per-video notes
- [ ] Topic guides

## Getting the transcripts (run on your own computer)

1. Install yt-dlp: `pip install -U yt-dlp` (or download `yt-dlp.exe` from its GitHub releases page on Windows).
2. From the repo root, run `tools/fetch_transcripts.sh`. On Windows, run the `yt-dlp ...` command inside it on one line in PowerShell.
3. Commit and push `transcripts/raw/`.

After that, Claude runs `python3 tools/clean_subs.py`, then writes the notes and guides.
