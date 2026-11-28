# Claude made EVERY ANIMATION in my horror Roblox game (AI video → mocap)

- **Video:** https://www.youtube.com/watch?v=4uufrxxUajs (8:58). Sponsored by Customuse.
- **Topics:** AI animation via video-to-mocap, Kling, FreeMoCap, rigging, multi-camera, Roblox mesh limits
- **Transcript:** [`transcripts/4uufrxxUajs.txt`](../transcripts/4uufrxxUajs.txt)

## Summary

This is the creator's "new meta" for AI animation, used for the monsters in the horror game **Find the Exit** (a maze in the woods; monsters are the Chaser, a stalker with a pickaxe, and the Crawler, on four legs). There's no mocap suit and no animator. The actor is an AI video: two AI videos of the character from two camera angles go into free mocap software, which produces real 3D motion. That motion goes onto the character's skeleton and into Roblox. It even works for non-human motion like a four-legged crawl, which a person in a suit can't do.

## Steps

### 1. Reference pictures of your character
- **Front, side and back**, all in the same pose. The video model uses them to keep the character consistent; otherwise you get a new face every clip.
- **Tell your AI:** "Write me picture prompts for my character from the front, the side and the back in the same pose."

### (Sponsor segment) Making the monster in Customuse
- Customuse is an all-in-one AI tool for Roblox: concept art, video, 3D models (including its own Roblox model), and rigging. It has an **MCP**, so Claude built the monster on its canvas by itself.
- Model: **Tripo P2 preview** (set to private), about 1.5 min to the shape, then Tripo Retexture to paint it.
- Weapons: concepts made with Nano Banana Pro (old axe, spear, pickaxe), then turned into Roblox weapons with Customuse's **CR 1.2** model ("Roblox multi-view" plus "Roblox weapons" with 4 views, set private).
- Rigging: one node adds a full skeleton including fingers.
- Customuse also offers Kling and Seedance 2.5 video. The video description has a promo code.

### 2. The videos with Kling
- **Kling 4.0** through its **Claude Code plugin**: add the plugin from Kling's GitHub, install it, run `/mcp` and sign into your Kling account (no API key). It shows the settings and price and waits for your OK before spending.
- Seedance 2.5 also works but costs more: about **$0.23/s at 720p**, vs about **$0.10–0.13/s** for Kling.
- Best practice: give it **the same three pictures every time** and keep clips **5 seconds**.
- Prompt structure: the three pictures, an empty studio, one camera on a tripod, then the motion second by second, plus sounds.
- **Two cameras needed for mocap** (same moment, two angles):
  - Asking for one video with two side-by-side views gave the same camera twice.
  - **Fix:** generate camera 1 as its own video, then feed **that video back in as the reference** and ask for the same take from a different camera.
  - Kling sometimes copies the first camera anyway, so the AI **checks every pair**. If the silhouettes are nearly identical, it's a copy.
  - Weird but effective fix: ask for the second camera in a **pale green studio** (change the room color). One move (side swing) never got a second view in 10 tries.
- Totals: 20 moves × 2 cameras. A 5-second pair is about 110 Kling credits; with retries about 4,300 credits total.
- **Tell your AI:** "Make a 5-second Kling video of my character from these three pictures. Then make the same moment from a second camera with the first video as the reference." and "Check the second camera really moved. If it's a copy, ask again in a different colored studio."

### 3. FreeMoCap
- Free, open-source motion capture from normal cameras. Setup is shown in [the sword animations video](https://youtu.be/X8L-mP92zcA).
- Its tracker finds **133 points** (body, hands, feet, face) per frame in both videos.
- **No calibration board** in AI videos, so the AI **works out the camera positions from the body itself**, using the joints as the matching points.
- FreeMoCap's own 3D step worked for the slow crawl, but on fast moves bones grew and shrank. Fix: **fit one body to both videos with fixed bone lengths** over the whole clip.
- **Tell your AI:** "Track my character's joints in both videos with FreeMoCap's tracker. There's no calibration board, so work out the cameras from the body, then fit one body with fixed bone lengths."

### 4. Put it on the monster
- Skeleton built from the capture: **68 bones plus 1 for the pickaxe**. The pickaxe was tracked in both videos too, so it swings where the video's swung.
- **Check from the same camera as the video:** the video, the model, and both overlaid.
- Fixes made:
  - Jaw half on the neck (mouth hanging open), so the whole head became one solid piece.
  - Fingers 14 mm inside the handle, so they now wrap around it.
  - The pickaxe flew out of his hands in the smash, so both fists are now locked on it and shaking is cut by more than half.
- **Tell your AI:** "Put this motion on my monster skeleton. Show it over the video from the same camera and fix anything that goes through his body."

### 5. Into the game
- **Roblox mesh limit: 20,000 triangles per mesh**, so the monster is split into **3 parts** with invisible seams.
- 12 clips became the 14 moves the game needs (walk, overhead swing, jump-down...). The game's AI picks which one plays.
- **Tell your AI:** "Split my monster at Roblox's limit and put his clips in the game."

## Whole workflow
Pictures → two AI cameras → FreeMoCap tracker → one fitted body → skeleton → game.

## Resources
- Kling Claude plugin: https://github.com/klingai-tech/claude-plugin
- FreeMoCap: https://github.com/freemocap/freemocap
