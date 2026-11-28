# Sound & music

Sources: [AI sound effects](../notes/i-3U2GPSVVk-ai-game-sound-effects.md), [viral sword game devlog](../notes/LWx1TePJU84-viral-sword-game-made-with-ai.md), [realism video (city sounds)](../notes/fE1D4aqGnn4-realistic-roblox-graphics-27-steps.md)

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

## Music
- **ComfyUI** (free, local) with **YuE 2** (free music model). Describe the style, it writes sheet music, then plays it.
- Wanted instrumental but it kept singing? Delete the vocal part from the generated sheet music, then run a **vocal remover** on the result.
- Game songs need to loop seamlessly.

## Ambience
City hum, cars and crossing signals can be generated with code (shown in the realism video).
