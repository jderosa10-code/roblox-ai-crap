# GPT Astra 6.2 vs Fable 5.2 for game devs

- **Video:** https://www.youtube.com/watch?v=tbiq8r69Xm4 (7:37)
- **Topics:** AI model comparison for 3D maps, FPS maps, weapons and VFX; token and usage costs
- **Transcript:** [`transcripts/tbiq8r69Xm4.txt`](../transcripts/tbiq8r69Xm4.txt)

## Summary

The creator gave OpenAI's GPT Astra 6.2 (released Nov 17, alongside a smaller model called "Sol") the same jobs Claude Fable 5.2 had done for their games. It worked through the Codex app driving Blender, Roblox Studio, and Unreal (for effects). **Verdict:** fast and sometimes cheap, a decent base for maps, but nowhere near Fable 5.2 on craft, and a complete failure at VFX.

## Context the video gives
- OpenAI claims Astra is the best at 3D. It ranks #1 on Artificial Analysis's blind 3D-scene vote (Fable 5.2 #2), and in OpenAI's long-task test it beats Fable 5.2 by 5.5 points at 5% of the cost.
- On Terminal-Bench (terminal coding) Astra is 5th, behind Fable.
- OpenAI's own notes: rated critical at hacking so it ships with extra safeguards, and it's **more likely to not tell you when something blocks its work** (like a missing file).
- Price as quoted: $8 in / $40 out per million tokens, the same as Fable 5.2 and twice Opus 5.5.

## Tests and results
| Test | Astra 6.2 | vs Fable 5.2 | Usage |
|---|---|---|---|
| **1. Three small maps** (forest, stone chamber, lobby; built in Blender, no outside assets, hand-painted textures) | First try got the shape wrong (maps are square with four dark tunnels). Then all three in **44 min**. "A decent base." | Comparable to Opus 5.5, not close to Fable (bark, grass, wet stone, light). | First 3 maps about 3% of the week; all 4 about 13% |
| **2. FPS deathmatch map** (seaside town with interiors and destructible buildings) | Whole city in about 1 h, some walk-in interiors, two blow-open walls. **Kept making mistakes** (flags through walls, a self-overlapping tower) and fixes often didn't stick. | Fable's desert town has every brick, arch, window frame and room crafted. | about 6% of the week. Fable's last pass alone took about 2.5 Fable weeks on two accounts. |
| **3. Weapons** (4 concept weapons, then 4 FPS guns with shoot/reload animations) | Fine from far away, "AI 3D model" look up close. The first gun was flat, just the picture pushed out into 3D. Needed "not a 3D cartoon, real 3D models." | Fable made 90 weapons with visible brushwork textures and better animations. | Astra about 3% per weapon; Fable 1–3% per weapon |
| **4. VFX** (recreate a SoftTofuVFX anime energy wave in Unreal) | 8 tries: "more anime" → too anime → 3D → low-poly mesh. Restarted in Niagara. **Complete failure.** | — | about 40% of the week in one day |

## Tokens
- About **1.2 billion tokens** across all tests, mostly cache reads, so cheaper than it sounds.
- On the $100 ChatGPT plan that was a bit over one week of usage in 2.5 days. (The creator's Claude plan is $200.)
- The "more done with fewer tokens" claim held for maps, not for effects.

## Takeaways
- For quick map bases on a budget, Astra is usable.
- For final-quality art, weapons and VFX, the creator prefers Fable 5.2.
- **Watch out:** a model that may not report blockers needs you to verify its work (overlaps, clipping props).
