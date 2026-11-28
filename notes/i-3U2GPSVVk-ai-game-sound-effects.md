# Claude is Crazy at making GAME SOUND EFFECTS (fal / Replicate APIs)

- **Video:** https://www.youtube.com/watch?v=i-3U2GPSVVk (8:09)
- **Topics:** AI sound effects, using AI model APIs (fal, Replicate), API key safety, batch generation, audio cleanup, uploading to Roblox, playback variation
- **Transcript:** [`transcripts/i-3U2GPSVVk.txt`](../transcripts/i-3U2GPSVVk.txt)

## Summary

**339 sounds** (every swing, hit and coin) for Pull Out the Sword, and the ones used in the game cost about **$1.50**. Made with Claude Opus 5.5 driving the **Sonilo** model on **fal.ai** through its API. The video doubles as a beginner's guide to letting your AI use any model API. You don't need to code.

## What you need
An AI agent (Claude or Codex), a fal account, and a few dollars of credit. Most sounds cost under a cent.

## Steps

### 1. What's an API, and keeping your key safe
- An API is the website for code: your AI sends "make me a sword swing" and a sound comes back.
- A **key is like a password, and every use costs money.** **Never paste it into a chat**, not to your AI or anyone else.
- Save it once as an **environment variable**. On Windows: `setx FAL_KEY "your-key"`, then open a new terminal.
- **Tell your AI:** "I saved my key as FAL_KEY. Read it from my environment and never print it."

### 2. Pick a model on fal
- Make an account, add a few dollars and create a key (the only manual part). Search "sound effects" and each model page shows its price.
- The chosen model costs under 1/5 of a cent per second, so a sword swing is under half a cent.
- The first model tried (ElevenLabs) failed. "More anime, more ka-ching" made half the game go ka-ching. Switched to **Sonilo**: same site, same key, one line of code.
- **Tell your AI:** "Find me a sound effects model on fal and tell me what it costs before you use it."

### 3. Describe the sound
- Test by hand on the website first. *"anime strong sword attack swing"* became the sound of the whole game. 10 sounds were made by hand, 329 through the API.
- **Every prompt has two parts:** what it is ("two steel swords clashing hard, a bright ringing clang") **plus the same style line at the end**: *"anime, loud, aggressive, punchy, exaggerated, no music, no voice"*.
- **Keep it short.** A sword swing is under 1 second.
- **Tell your AI:** "Write a prompt for every sound in my game and end each one with my style line."

### 4. Make them all at once
- The AI writes a list (name, prompt, length, number of takes) and one script sends it all. **It shows the price first and runs only when you say go.**
- Example: 5 sounds × 2 takes cost about 2 cents and took 40 s. The full game was 478 takes.
- **Tell your AI:** "Make every sound on this list with fal, two takes each, and show me the price before you run it."

### 5. Clean them up
- Most takes start with silence, which is lag in a game. One heavy swing hit almost a full second in.
- **Trim to where it gets loud and normalize loudness.** Check for takes that came back silent (hover, sprint, pickup).
- **Your AI can't hear.** It can measure but can't judge. An explosion sounded like a balloon losing air and the AI was fine with it. **You listen and pick.**
- **Tell your AI:** "Cut the silence, match the loudness, and play me every take so I can pick."

### 6. Into Roblox
- The Roblox Open Cloud API lets the AI upload every file and write every asset ID into the game.
- **Check that they passed moderation.** 8 sat in review and played nothing.
- Playback: **a random take plus slightly random pitch each time**, so 100 hits don't sound like a machine gun. In the dungeon, **a hit that repeats too fast plays quieter**, so hordes stay clean.
- **Tell your AI:** "Upload these to Roblox, check they all pass moderation, and give every sound a little random pitch."

### 7. Replicate
- Same idea: account, key saved on your PC, model, price. The same swing on Stable Audio cost **$0.20**, about 100× the fal price.
- The creator mostly uses Replicate for images: trailer frames and thumbnails from Nano Banana, 151 pictures at about $0.05 each.
- **Tell your AI:** "Use my Replicate token from my environment and make this sound on Replicate too."

### 8. Everything else
- Same key and code pattern for images, video, 3D, voices, upscaling and background removal. fal has 1,000+ models, Replicate thousands.
- **Video-to-sound:** give Sonilo a silent gameplay clip and it makes matching sound.
- **Tell your AI:** "Find me a model on fal or Replicate that can do this and show me the price before you run it."

## What it gets wrong
1. **It can't hear.** You're the ears.
2. **Timing.** The hit lands wherever the model puts it, so your code must find it (trim).
3. **Too sharp.** Crows were so annoying they got muted.
4. **Key leaks** mean someone else spends your money. Keep it on your PC.

## Resources
- fal: https://fal.ai
- Replicate: https://replicate.com
- The creator's style line and sound list are in their Discord.
