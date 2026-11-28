# Animation

Sources: [Unreal anims + FreeMoCap](../notes/X8L-mP92zcA-sword-animations-unreal-and-freemocap.md), [Kimodo vs Roblox Prompt-to-Animation](../notes/pfxclxnZYxs-roblox-ai-vs-nvidia-kimodo-animations.md), [AI video → mocap](../notes/4uufrxxUajs-ai-video-mocap-monster-animations.md)

## Four ways to get animation without animating
| Method | Best for | Notes |
|---|---|---|
| **Existing Unreal animations, retargeted** | Weapon combat (the creator's main method) | Buy or get free packs on Fab (check the license allows use outside Unreal). Headless Unreal Python exports bone transforms, then the AI maps 71 bones to 15 R15 parts. |
| **FreeMoCap with real cameras** | Moves no pack has | 2–3 cameras plus a printed checkerboard. **Set the detector to MediaPipe** to get a Blender file. Runs on CPU. |
| **Roblox Prompt-to-Animation** (Studio beta) | Quick R15 clips in one click | Enable via File → Beta Features → "Animation Generation in Assistant", then `/generate animation`. Every clip is saved to your account. Dramatic but chunky. |
| **NVIDIA Kimodo** (local, free) | Smooth, natural human motion | Needs Llama 3 8B access on Hugging Face and about 17 GB download. Works on AMD (AMD PyTorch, text model on CPU). Must be retargeted to R15/R6. |
| **AI video → FreeMoCap** | Custom or non-human creatures, weapons in hand | Kling videos from 2 camera angles, FreeMoCap tracking, then fit a body with fixed bone lengths. |

## Prompting
- **Describe the body motion, not the move's name.** Neither model knows "Floss" or "kamehameha".
- Kling: give the same front, side and back pictures every time, 5-second clips, an empty studio, a tripod camera, and the motion second by second.

## Retargeting tips
- Fingers and twist bones get dropped. The spine collapses to 2 pieces.
- **Weapons: work backwards (IK).** Place hands on the weapon first, then bend the arms to reach. Roblox's short arms and brick torso make copied angles miss the grip.
- **Check every frame for blade against body** and move the hands to clear it (1,700 bad frames down to 67).
- **Store the weapon's path in the animation data** so the server swings the same blade the player sees (fair hit detection).
- Mocap has no floor: put the lowest foot on the ground every frame. Straight arms lose twist, so keep the last good bend. Low-fps video ruins fast moves.
- Map each Roblox part to the joint span it covers (upper arm is shoulder to elbow, and so on).
- Scale by **leg length** and plant feet where contacts occur, to fix floating or sinking.
- R6 has no elbows or knees, so point limbs from shoulder to hand and hip to foot.

## Multi-camera tricks (AI-video mocap)
- Generate camera 1, then feed it back as the reference for camera 2.
- Check that the two silhouettes differ. If camera 2 copied camera 1, regenerate with a different-colored studio (pale green worked).
- No calibration board: solve the camera positions from body joints.

## Cleanup checklist
- Overlay the model on the source video from the same camera.
- Fix interpenetration (fingers inside handles, weapons through the body).
- Lock hands to weapons and reduce jitter.
- Respect the 20k-triangle mesh limit (split the character).

## Automation
- Turn on **Studio as MCP server** (Assistant → Manage MCP Servers) so Claude Code, Codex or Cursor can drive Studio, including batch animation generation.

## Verdict (as of these videos)
Pure text-to-animation is good for many single moves. Complex attack combos are still rough, so **use existing animations when you can and mocap the moves nobody has.**
