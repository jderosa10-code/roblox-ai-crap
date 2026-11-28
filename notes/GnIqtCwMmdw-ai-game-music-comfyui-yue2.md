# AI is getting insane for GAME OST (ComfyUI + YuE 2)

- **Video:** https://www.youtube.com/watch?v=GnIqtCwMmdw (7:16)
- **Topics:** local AI music, ComfyUI, YuE 2, removing vocals, variants and tempo changes, seamless loops, Roblox audio upload limits
- **Transcript:** [`transcripts/GnIqtCwMmdw.txt`](../transcripts/GnIqtCwMmdw.txt)

## Summary

**40 songs (77 min)** for Pull Out the Sword, generated locally for free with **ComfyUI + YuE 2**, driven by Claude Opus 5.5. No music reading needed. The biggest problem: the model really wants to sing.

## What you need
- An AI agent (Claude or Codex), **ComfyUI** (free, open source) and **YuE 2**.
- A GPU. The official page asks for NVIDIA with 24 GB; the creator's AMD 16 GB card still runs it.

## Steps

### 1. Get ComfyUI and YuE 2
- comfy.org → download, install → **Templates → search "YuE"**. Two workflows:
  - **Text to music:** a song from a few words.
  - **Music cover:** audio-to-audio, a new version of a song you give it.
- The model download is about 4 GB on first use. (The creator's exact workflows are in their Discord.)
- **Tell your AI:** "Install ComfyUI and the YuE 2 model on my PC."

### 2. Describe the song
- Two boxes:
  - **Style** is tags: genre, instruments, mood. Example: *samurai, hip hop, lo-fi, shamisen, taiko drums, instrumental*.
  - **Lyrics:** leave the words empty and only list the sections (intro, verse, chorus).
- **It writes real sheet music first (text: melody plus chords), then plays it**, so your AI can read and edit it.
- 105 s of music took 81 s to generate.
- **Tell your AI:** "Make me a chill samurai hip-hop song for my game."

### 3. Delete the singer
- Even with "instrumental" and empty lyrics, **it sang in the verse**. It was made for songs.
- **Fix, in the sheet music:** there's a singer line and an instrument line. Where the melody sits on the singer's line, **move every note down to the instrument line**. Same style, same seed, one change.
- Then run **every song through a free vocal remover**. Even the official guide says a silent vocal line doesn't guarantee no voice.
- **Tell your AI:** "Make this instrumental, move the vocal melody to an instrument, then run a vocal remover over it."

### 4. Make a lot (most are bad)
- **348 takes (10+ hours) for 40 keepers.** Your AI can generate overnight.
- **It can't hear.** The vocal remover once flagged a flute as a singer and the AI believed it. **You listen and pick.**
- **Tell your AI:** "Make me 10 versions of this song with different seeds."

### 5. Same song, new speed
- The dungeon gets faster as waves rise, so the same songs were needed but angrier. Use **Music cover**: it transcribes your song to sheet music, then you change the style and tempo and it replays it. (Example: a lobby song became the dungeon version.)
- **Only do this with your own songs.** It keeps the melody.
- **Tell your AI:** "Make a faster, angrier version of this song of mine."

### 6. Make it loop
- Restarting a song makes an audible jump. **Blend the last 3 seconds into the first 3.**
- **Tell your AI:** "Make this song loop with no gap."

### 7. Into Roblox
- Audio limits: **under 20 MB and under 7 minutes**. **ID-verified accounts get 2,000 free uploads every 30 days; otherwise 100.**
- The AI uploads them all with one API key and writes the IDs into the game. One script picks what plays (zone, tower, boss, duel), one song at a time, crossfading.
- **Tell your AI:** "Upload these to Roblox and give every zone its own song."

## What it gets wrong
1. **Singing.** Listen to every take, even after the fixes.
2. **Doesn't keep time.** Sheet music said 2:17, it played 2:04. Don't plan a drop to the second.
3. **Your computer.** The official setup is Linux plus a big NVIDIA card; anything else is at your own risk.
4. **License.** Creators can use it free, including commercially. **Companies must ask first.**

## Whole workflow
Describe it, delete the singer, make a lot, pick by ear, loop it, and ship.

## Resources
- ComfyUI: https://www.comfy.org/download
- YuE: https://github.com/multimodal-art-projection/YuE
