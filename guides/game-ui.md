# Game UI

Sources: [viral sword game devlog](../notes/LWx1TePJU84-viral-sword-game-made-with-ai.md), [layered game UI](../notes/e3U3lJDftOQ-ai-game-ui-layers.md), [YorusPhoto UI section](../notes/u5ig8f1Nzyg-yorusphoto-thumbnails-flipbooks-ui.md)

## Principles
1. **Research a game you like first.** Write down its open times, sizes, hover, press and buy feedback, and selection style.
2. **Build in layers, never one baked picture.** For example a card is 10 layers: glow, glass, color, folds, edge light, item glow, item, reflection, outline, gold line.
3. **Draw layers in white and tint them in-game.** Put light layers on black so they can be tinted and animated.
4. **9-slice frames** so one frame fits every size. Slice glass layers too, or you get dark strips.
5. **Full-screen menus over a blurred game**, not heavy framed windows.
6. **One timing table for everything.** Hover scale 1.04, press 0.98, windows open in 0.3 s, staggered cards.
7. **Selection means more light, not more color.**
8. **Keep only what's needed on screen.** A thin, see-through HUD.
9. On mobile, key prompts become tap buttons. **Test every window on computer, phone and controller.**

## Making the art
- **AI draws vector-like layers** (Fable in YorusPhoto) for the sharpest outlines and symbols.
- **An image model per layer** (GPT image via Codex): a key picture first, then solids on clear, then light on black. Gives the nicest glass, but outlines come out too thick.
- **Best: combine.** Draw the crisp parts and generate the glass.
- Have the coding AI write an **image shopping list** (every frame, icon and medal needed), then generate them in an image model. (About 800 images for the first game. Fine as a start, but it led to the baked-in "sticker" problems above.)
- Keep a running text file of every image prompt the UI still needs.
- When animating UI with an image model, **don't animate text**, and remove the background per frame.

## QA gotchas
- Roblox sizes text by line height, not letter height, so text came out about 1/6 too small.
- Put the design and an in-game screenshot side by side and diff every screen.
- 3D tilt on hover: put the card on an invisible panel in front of the camera and tilt the panel.
