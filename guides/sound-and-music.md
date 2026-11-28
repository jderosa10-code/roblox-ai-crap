# Sound & music

Sources: [AI sound effects](../notes/i-3U2GPSVVk-ai-game-sound-effects.md), [AI game music (ComfyUI + YuE 2)](../notes/GnIqtCwMmdw-ai-game-music-comfyui-yue2.md), [viral sword game devlog](../notes/LWx1TePJU84-viral-sword-game-made-with-ai.md), [realism video (city sounds)](../notes/fE1D4aqGnn4-realistic-roblox-graphics-27-steps.md)

## Sound effects workflow (about $1.50 for a whole game)
1. **API key safety:** save it once as an environment variable (`setx FAL_KEY "..."` on Windows, then open a new terminal). Never paste a key into any chat. "Read it from my environment and never print it."
2. **Pick a model on fal.ai** and check the per-second price first. The creator uses **Sonilo** (under 1/5 cent per second). ElevenLabs gave poor results in their test. Stable Audio on Replicate is about $0.20 per sound.
3. **Find your style by hand** on the website. Then every prompt is *what the sound is* plus **one shared style line** (for example *"anime, loud, aggressive, punchy, exaggerated, no music, no voice"*). Keep durations short (a swing is under 1 s).
4. **Batch it:** the AI writes a list (name, prompt, length, takes) and one script generates everything, **showing the price before running**.
5. **Clean up:** trim leading silence (it reads as lag), normalize loudness, and flag silent takes.
6. **You are the ears.** The AI can measure but can't hear quality. Listen and pick the takes yourself.
7. **Upload via the Roblox API**, write the IDs into the game, and **confirm moderation passed** (sounds in review play nothing).
8. **Playback variety:** random take plus slight random pitch each play. Duck repeated hits when they fire too fast (hordes stay clean).

Bonus: **video-to-sound** models can score a silent gameplay clip.

## Music (40 songs, 77 min, free on your own PC)
1. **ComfyUI** (free) → Templates → **YuE 2**: *Text to music* for new songs, *Music cover* for new versions of your own songs. About a 4 GB model. Officially NVIDIA 24 GB, but it ran on AMD 16 GB.
2. **Style box** gets tags (genre, instruments, mood, "instrumental"). **Lyrics box** gets only section names (intro, verse, chorus).
3. It writes **text sheet music first** (melody plus chords), so your AI can edit it.
4. **It sings anyway.** Move every note from the singer's line to the instrument line (same seed), then run a **vocal remover** on every song. Listen to every take.
5. **Generate a lot, keep few:** 348 takes for 40 keepers. Use different seeds. You pick by ear; the AI can't hear.
6. **Same song, new intensity:** Music cover with a faster tempo or harsher style (lobby theme to dungeon theme). Only use your own songs.
7. **Loop:** blend the last 3 s into the first 3 s.
8. **Doesn't keep time** (sheet said 2:17, played 2:04), so don't time drops to the second.
9. **Roblox audio:** under 20 MB and under 7 min. ID-verified accounts get 2,000 uploads per 30 days, otherwise 100. Upload by API, one song per zone/boss/duel, crossfade between them.
10. **License:** free for creators, including commercial use. Companies must ask.

## Ambience
City hum, cars and crossing signals can be generated with code (shown in the realism video).
