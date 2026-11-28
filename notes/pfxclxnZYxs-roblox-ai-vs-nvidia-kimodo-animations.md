# Roblox's New AI vs NVIDIA's FREE AI Animations (Kimodo vs Prompt-to-Animation)

- **Video:** https://www.youtube.com/watch?v=pfxclxnZYxs (8:17)
- **Topics:** AI animation, text-to-motion, R15/R6 retargeting, Studio MCP
- **Transcript:** [`transcripts/pfxclxnZYxs.txt`](../transcripts/pfxclxnZYxs.txt)

## Summary

The same **95 moves** (flips, martial arts, dances, sword attacks, first-person, everyday) were generated with **NVIDIA Kimodo** (19 min total, local) and **Roblox's Prompt-to-Animation** (about 38 min, cloud). All were then put on R15 and R6, about 400 clips in total.

## The two tools
| | **NVIDIA Kimodo** | **Roblox Prompt-to-Animation** |
|---|---|---|
| What | Text-to-motion model trained on 700 h of mocap from 170 people | Studio beta (released Nov 5) |
| Runs | Your own PC | Roblox servers |
| Cost / license | Free. NVIDIA's license allows using output in a game you sell. | Free during beta |
| Output | Its own 77-joint skeleton (needs retargeting) | R15 clip directly |
| Speed | about 11 s per clip (AMD card) | about 18 s per clip, two took over 1 min |
| Feel | Smoother, calmer, closer to real mocap | Bigger, more dramatic, but chunky. The head went through the floor in some clips, in Studio too. |

Roblox hasn't said which model it uses. Nothing public says it's Kimodo.

## Installing Kimodo (including on AMD)
1. **Hugging Face:** make a free account, open the **Llama 3 8B Instruct** page, fill in the form and accept Meta's license. It's approved by hand (about 30 min for the creator).
2. Create a **read token** in settings and log in from the terminal (`hf auth login` / `huggingface-cli login`).
3. Install Python, PyTorch, and Kimodo. **On AMD:** use AMD's PyTorch build for Windows, and run the text model (Llama) on the **CPU**.
4. The first run downloads about **17 GB** (mostly Llama). After that, about 10 s per prompt.
- **Tell your AI:** "Install NVIDIA's Kimodo on my computer. I'm already logged into Hugging Face. If my card isn't NVIDIA, use AMD's PyTorch and run the text model on the processor."

## Retargeting onto Roblox bodies
- Kimodo has 77 joints, R15 has 15 parts, R6 has 6.
- The converter points each Roblox part at the joints it covers (upper arm runs shoulder to elbow, forearm runs elbow to wrist, and so on).
- **Floating or sinking feet:** scale the body by **leg length** and plant the feet on the floor wherever Kimodo says they touch it.
- **R6** has no elbows or knees, so each arm points shoulder to hand and each leg hip to foot.
- All 95 on both rigs took under 1 minute.
- Roblox's clips are R15-only (Roblox says they don't play right on R6 yet), so the same converter makes R6 versions.
- **Tell your AI:** "Put this Kimodo animation on a Roblox R15 body, stand its feet on the floor, then make an R6 version."

## Using Roblox Prompt-to-Animation
- Enable it in Studio: **File → Beta Features → "Animation Generation in Assistant"**. Then type `/generate animation` in the Assistant.
- **Automate it via Studio MCP:** Assistant → Manage MCP Servers → **Enable Studio as MCP server**. Claude Code, Codex and Cursor can connect.
- **Tell your AI:** "Use Roblox Studio's generate animation to make these animations on R15 dummies, each as long as its prompt says."
- **Note:** every generated animation is saved to your Roblox account. (The creator now owns about 100 animations of a noob doing anime poses.)

## Head-to-head highlights
- **Neither knows moves by name** (kamehameha, the Floss). **Describe the body motion, not the name.**
- Flips: both nailed the backflip. On the side flip Kimodo flips, while Roblox cartwheels. On the tiger jump Kimodo dives and rolls, and Roblox's was broken.
- Martial arts: Roblox kicks higher and landed a Muay Thai push-kick, elbow and knee combo. On the butterfly kick Kimodo did a jump kick, while Roblox spun and fell over.
- Dances: Kimodo did Gangnam Style wrist-crossing and a real Fortnite default dance. Roblox mostly moved its wrists. Neither could Floss.
- Swords: Kimodo keeps the blade up on an overhead slash. Roblox's hand turned the blade backward through its own body.
- First person (camera in head): ladder climb, door opening (Kimodo 10 s vs Roblox 44 s), carrying a box.

## Verdict
- Free, fast and in your control: **Kimodo**. One click in Studio with an instant Roblox clip: **Prompt-to-Animation**. Or have your AI run both and keep the best.
- AI animation is useful for certain moves, but not yet for complicated attacks and combos.

## Resources
- Kimodo: https://github.com/nv-tlabs/kimodo
- Roblox Prompt-to-Animation beta: https://devforum.roblox.com/t/studio-beta-generate-r15-animations-from-a-prompt-plus-optional-r6-motion-rebuilder/4977709
