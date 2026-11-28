# How Opus 5.5 built my entire game map in Blender

- **Video:** https://www.youtube.com/watch?v=Ba0kl4rTOLo (5:56)
- **Topics:** Blender MCP setup, AI modeling by Python, parametric headless build scripts, modular zone kits, pre-cut destructibles, mesh QA
- **Transcript:** [`transcripts/Ba0kl4rTOLo.txt`](../transcripts/Ba0kl4rTOLo.txt)

## Summary

Every world model in Pull Out the Sword (the sky arena, 8 zones, every breakable) was built by code: **114 scripts, about 39,000 lines of Python**, all written by Claude. You need Blender (free) and an AI that can run things on your PC (Claude, or Codex in the ChatGPT app). No Python or Blender knowledge required.

## Steps

### 1. Why it works
Everything you click in Blender is secretly a line of Python (see Blender's **Info editor**). So the AI doesn't need a mouse; it writes the lines.

### 2. Connect your AI to Blender (MCP)
- **Blender's official MCP** from Blender Lab is free and needs **Blender 5.1+**.
- **Tell your AI:** "Set up Blender's official MCP and connect it to my Blender" (give it the page link).
- If it needs your help, it's one of two things:
  - **Drag the add-on from the page into Blender twice.** The first drop adds Blender's repository, the second installs it.
  - Turn on **Allow Online Access** in Preferences or the add-on won't start.
- Connected when it says "server is running".
- ⚠️ **Blender's own warning:** this runs whatever code your AI writes with no sandbox. They recommend a VM or a PC with nothing sensitive. At minimum, **save your work first**.

### 3. Build something live (good for one model)
- Prompt: "Build a sword stuck in a stone on a floating island, low poly for my Roblox game."
- **The AI can see:** it screenshots Blender and inspects it. It noticed the sword looked like a stick and thickened it; moving one tree dragged two treetops along, so it put them back; enlarging the island swallowed the rock, so it measured the ground and fixed it.
- Result: 760 triangles in under 3 min with zero mouse use.

### 4. Build with scripts (for a whole game)
- For a whole game you want something **re-runnable**. **Tell your AI:** "Build this arena from my concept picture with a script and run it in the background."
- The sky arena is about 1,200 lines of Python. **Blender doesn't even open.** It builds headless and exports for Roblox: 70,000 triangles in 8 s.
- **Every size is a number at the top of the file.** "Make it 12 rows of seats" and the stairs, towers and walls all follow, in 3.5 s.

### 5. A whole zone = a box of Lego
- **Tell your AI:** "Make a kit of pieces for this zone with mountains all around it." Blender builds the pieces and **the game's code places them**.
- Result: 8 zones from **1,037 meshes**. 24 garden styles, each basically a list of colors and shapes.

### 6. Breaking things (pre-cut destruction)
- Cutting a mesh at runtime is too heavy for Roblox. **Tell your AI:** "Cut every breakable four ways ahead of time so my sword can slice them."
- 4 cuts, **8 shards with every cut face filled in**. In game, **the cut that best matches your swing direction is picked**, so it looks like you sliced it.
- The arena floor works the same way: 8 pieces pre-cut.

## What it gets wrong
1. **The first try usually isn't good enough.** Note: "the thing lacks detail", and it rebuilt the whole thing.
2. **Inside-out faces:** Roblox only draws front faces, so parts vanish. **Tell your AI:** "Check every model for inside-out faces."
3. **Flicker (z-fighting):** two faces in the same spot. **Tell your AI:** "Some faces flicker, fix it." It offset them **1/20 of a stud**.
- **The real trick: every mistake becomes a rule, and every rule goes in a script, so you only fix it once.**

## Last step
**Tell your AI:** "Upload it and load it in Studio."

## Whole workflow
Connect it, talk to it, and turn what works into a script.

## Resources
- Blender official MCP server: https://www.blender.org/lab/mcp-server/
