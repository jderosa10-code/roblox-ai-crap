# Animation

Sources: [Kimodo vs Roblox Prompt-to-Animation](../notes/pfxclxnZYxs-roblox-ai-vs-nvidia-kimodo-animations.md), [AI video → mocap](../notes/4uufrxxUajs-ai-video-mocap-monster-animations.md)

## Three ways to get AI animation
| Method | Best for | Notes |
|---|---|---|
| **Roblox Prompt-to-Animation** (Studio beta) | Quick R15 clips in one click | Enable via File → Beta Features → "Animation Generation in Assistant", then `/generate animation`. Every clip is saved to your account. Dramatic but chunky. |
| **NVIDIA Kimodo** (local, free) | Smooth, natural human motion | Needs Llama 3 8B access on Hugging Face and about 17 GB download. Works on AMD (AMD PyTorch, text model on CPU). Must be retargeted to R15/R6. |
| **AI video → FreeMoCap** | Custom or non-human creatures, weapons in hand | Kling videos from 2 camera angles, FreeMoCap tracking, then fit a body with fixed bone lengths. |

## Prompting
- **Describe the body motion, not the move's name.** Neither model knows "Floss" or "kamehameha".
- Kling: give the same front, side and back pictures every time, 5-second clips, an empty studio, a tripod camera, and the motion second by second.

## Retargeting tips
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
Good for many single moves. Complex attack combos are still rough.
