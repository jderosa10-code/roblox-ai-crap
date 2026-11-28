# Make Roblox game trailers with AI

- **Video:** https://www.youtube.com/watch?v=1v87Baic6Dc (8:31)
- **Topics:** trailers, in-game cinematic director, beat-synced editing, OBS automation, color grading, AI video (Seedance), Roblox trailer rules
- **Transcript:** [`transcripts/1v87Baic6Dc.txt`](../transcripts/1v87Baic6Dc.txt)

## Summary

Two trailers for Pull Out the Sword, both made with Claude Opus 5.5:
1. **Free:** the game plays its own trailer. A scripted in-game director is recorded with OBS and cut and graded with code.
2. **Paid:** an AI video. Key-frame pictures plus a rough Blender animatic go into the Seedance 2.5 video model (a 28-second take cost about $8).

Free tools: Roblox Studio, OBS, FilmCraft (open-source Premiere-like editor). You also need a song.

## Part 1: the free trailer (the game plays itself)

### Step 1: The song comes first
Every cut lands on the music. The AI measures the tempo (about 130 BPM, so one bar is under 2 s) and builds a **beat grid**. **Scenes get lengths in bars, not seconds**, and **the drop is bar 0**. When a scene gets shorter, everything after it shifts and stays on beat.
- **Tell your AI:** "Measure my song's tempo, make me a beat grid, and put every scene on a bar."

### Step 2: The shot list
Say what you want people to see in order (pull the sword, slicing, towers, bosses, garden, trading, a final giant clash). The AI turns it into a list: which bar, what shows, and the big on-screen words.
- **Tell your AI:** "Here's everything I want to show. Make a shot list on my beat grid."

### Step 3: A director inside the game
- Nobody plays. The AI writes a **director that runs inside the game**. Each scene is a small program: where the camera goes, who stands where, and what they do on which bar.
- **The fighters are client-only copies** (only your screen sees them), so they hit exactly what the script says every take.
- Over 8,000 lines of trailer code, all AI-written.
- **Tell your AI:** "Write this as a trailer scene in my game with its own camera and copies of my characters on the bars from my shot list."

### Step 4: Watch it (the first version looks terrible)
- Problems: people floating in nothing (the room loaded late), a player slicing ships that never appeared, someone running in place. **The AI can't watch the video the way you do.** About 20 rounds of notes ("8 cuts and a shaking camera" became "one smooth move").
- **The big fix: preload by playing the whole trailer once behind a black screen in silence**, so every sword, room and texture has rendered before the real take.
- **Tell your AI:** "Load everything first. Play the whole trailer once behind a loading screen, then play it for real."

### Step 5: Record with OBS
- The AI writes OBS's settings, points it at the game window, and starts and stops recording itself.
- **Tell your AI:** "Set up OBS to record my game window at max graphics, then start and stop the recording yourself."
- **Trap 1: Studio's blue focus outline** appeared down the side of every export. Crop it out.
- **Trap 2: audio is about 0.1 s late.** The AI finds one flash and its sound and realigns them. **Tell your AI:** "Find the first flash and its sound in my recording and line them up."

### Step 6: Cut with code, color in FilmCraft
- Every take is placed by the song itself, so cuts land on the frame. Scenes recorded in different places join invisibly.
- **FilmCraft** (free, open source, "basically Adobe Premiere"). **Tell your AI:** "Download FilmCraft from GitHub, build it and open my trailer in it." It then drives the editor from the terminal: a per-scene color balance, then one look over everything.
- **Tell your AI:** "Cut my takes together by the song, grade every scene and level the sound."

### Roblox game-page trailer rules
- **3 video uploads per month, and rejected ones still count.**
- One audio track. **No voiceover, no songs with lyrics, nothing that reads like an ad.** The page trailer has no slogans, only gameplay.
- **Tell your AI:** "Make a 60-second cut for my Roblox page. Real gameplay only, no words that sound like an ad."

## Part 2: the AI video trailer (paid)

### Step 7: The pictures
Write the story as **key moments** with **one picture per moment** (one thing happening, not three). Nano Banana on Replicate: about 30 frames at about $0.05 each.
- **Tell your AI:** "Write my story as key moments and write a picture prompt for each one."

### Step 8: Animatic in Blender
A rough version of the whole trailer: the game's real armor, swords and boss on plain blocks, 34 shots, **ugly on purpose**. It's the script that tells the video model camera, positions and timing.
- **Tell your AI:** "Build my script as an animatic in Blender: simple blocks for the world, my game's models for the characters, one camera per shot."

### Step 9: Seedance 2.5
- Via BytePlus ModelArk's API (also on fal and Replicate with the same kind of API). Each request has 3 parts: **the animatic (the script), the pictures (the style), and the prompt (what happens, with lines in Japanese).**
- Up to 30 s per generation, so it was made in 4 parts. A 28 s take cost about $7.75.
- **Tell your AI:** "Send this animatic, these pictures and this prompt to the video model and show me the price before you run it."

### Step 10: What it gets wrong
- **A fake fireball in the animatic came out as a flat yellow disc.** Fix: remove the placeholder effects and **blur the animatic on purpose** so only camera and timing get through.
- **It shows things before they happen** (the tower was cut before the slash arrived). Fix: write actions in order, cause first, then effect.
- **Tell your AI:** "Describe every action in order, the cause first, then the effect."

### Last step: Sound
Seedance produced Japanese voices. Music and subtitles were added in code afterwards. For the final, a few pictures were fixed and it was regenerated at 1080p from the pictures alone.
- **Tell your AI:** "Join the parts, lay my music under the voices, and burn in the subtitles."

## Resources
- Seedance 2.5: [BytePlus](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5), [fal](https://fal.ai/models/bytedance/seedance-2.5/reference-to-video), [Replicate](https://replicate.com/bytedance/seedance-2.5)
- FilmCraft: https://github.com/storytold/filmcraft
- OBS: https://obsproject.com
