# How I made all my Roblox sword animations with Opus 5.5

- **Video:** https://www.youtube.com/watch?v=X8L-mP92zcA (6:37)
- **Topics:** retargeting Unreal animations to R15, FreeMoCap setup, weapon IK, blade/body collision cleanup, server-side hit detection
- **Transcript:** [`transcripts/X8L-mP92zcA.txt`](../transcripts/X8L-mP92zcA.txt)

## Summary

AI can't animate yet ("I asked it for a sword swing and got a folding chair falling down the stairs"). Two ways that work, and both can be free:
1. **Existing Unreal animations moved onto a Roblox body.**
2. **Free motion capture with FreeMoCap** for moves that don't exist yet.

You need an AI agent, Unreal Engine, Blender and FreeMoCap (all free), plus some sword animations (bought or free).

## Way 1: existing Unreal animations

### Step 1: Get the moves
- **Fab** is a good place to buy them and has a free filter. **Check the license allows use outside Unreal.** Add them to an Unreal project.
- They're usually made for the Unreal Mannequin: **71 bones** including fingers and twist bones. R15 has **15 parts** and no fingers.

### Step 2: Export from Unreal without clicking
- Unreal can run a Python script **headless** (no window). The AI writes one that saves every bone's transform on every frame. Now it's just numbers the AI can read.
- **Tell your AI:** "Open my Unreal project with no window and export every bone of this clip frame by frame."

### Step 3: 71 bones onto 15 parts (the hard part)
- Fingers and twist bones are dropped. The spine folds into 2 pieces. Each arm and leg copies where the real one points.
- **Problem:** the Roblox body has short arms and a brick torso, so copying angles makes **the hands miss the sword**.
- **Fix: work backwards (IK).** Put the hand on the sword first, then bend the arm to reach.
- **Tell your AI:** "Move this onto the Roblox R15 body and keep both hands on the sword."
- **Blade through body:** a long sword on a short body stabs the torso. Across all weapon types that was **1,700 frames**. The AI checks every frame for blade against body and, when they touch, moves the hands to clear the blade. That got it down to **67** frames.
- **Tell your AI:** "Check every frame and keep the blade out of the body."
- 8 weapon types: sword, katana, short blade, dual blades, axe, spear, greatsword, hammer.

### Step 4: Into the game
- **Tell your AI:** "Turn these into game data and play them on my character."
- **The sword is in the data too, frame by frame, so the server swings the exact same blade you see. If it looks like it hit, it hit.**

## Way 2: FreeMoCap (motion capture with normal cameras)
1. **Install:** freemocap.org, then Download and run the installer. If Windows SmartScreen warns you, click More info, then Run anyway. (Or: "Install FreeMoCap for me.")
2. **Film:** 2–3 cameras (webcams, GoPros, phones) around one spot. **Print a checkerboard** and wave it where every camera can see it so the app can work out camera positions. One camera works but gives only flat 2D (no depth). Then do your moves in the middle.
   - Or just hand your AI the videos: "Use FreeMoCap to turn these into an animation."
3. **Import:** Playback → Import videos (one per camera) → enter board size → Calibrate (about 15 s).
4. **Key setting: change the detector to MediaPipe**, otherwise you won't get a Blender file. Then Process Mocap. A short clip took 45 s on CPU only, no GPU needed. Output: a Blender file with a moving skeleton, plus FBX/BVH.
5. **Onto Roblox:** "Take this capture and put it on a Roblox R15 body." With no bones to copy, it aims each part at the tracked dots (shoulder to elbow, elbow to wrist, hip to knee).

### What it gets wrong
- **Straight arms:** the dots can't tell the twist, so it keeps the last good bend.
- **Body only.** It doesn't know you're holding a sword, so that's a separate step.
- **Doesn't know where the floor is.** Every frame, put the lowest foot back on the ground.
- **Only as good as your video.** The example was 6 fps; fast moves need much more.

## Advice
**Use existing animations when you can, and mocap the moves nobody has.**

## Resources
- FreeMoCap: https://freemocap.org (the demo uses FreeMoCap's own test recording)
