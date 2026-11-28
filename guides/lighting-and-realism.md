# Lighting & realism

Sources: [27-step realism](../notes/fE1D4aqGnn4-realistic-roblox-graphics-27-steps.md), [stylized desert town](../notes/uwIY2SN4zoI-ai-stylized-3d-maps-desert-town.md)

## Realistic look: quick checklist (in order)
1. `RenderFidelity = Precise` on big meshes (stops far meshes thinning out).
2. SurfaceAppearance with **color + normal + roughness + metalness** maps.
3. `Lighting.EnvironmentDiffuseScale = 1`, `EnvironmentSpecularScale = 1`. **Without this, roughness and metalness maps do nothing.**
4. Real CC0 scans (ambientCG, Poly Haven). If a tiled scan's normal map averages out flat, rebuild it from the height map at the used scale.
5. Low sun: adjust `ClockTime` and `GeographicLatitude` (Roblox has no date). Seasons work by changing latitude.
6. A custom sky that matches the sun (warm gradient, or an AI 360° panorama cut into 6 faces). Turn 3D clouds off under a painted sky.
7. Atmosphere haze in the sunset color, plus a far skyline in the haze.
8. `ShadowSoftness = 0.2`.
9. Fake bounce light: invisible, shadowless lights in shaded streets.
10. Fake contact shadows: bake AO in Blender and lay it on the ground.
11. Bevel hard edges about 2.5 cm, add light grime, vary each building's shade, use leaf-card trees, and add **lots of street props** (the biggest single win).
12. Wet floor and slight gloss. Glass darker and glossier but see-through.
13. Neon signs around 55% plus real lights in front of big screens.
14. Post: Bloom, then SunRays, then a light ColorCorrection, then DepthOfField (high graphics only), then dust particles.
15. In the video edit: motion blur, grain, vignette.

## Stylized (anime watercolor) look
- Everything **matte, zero shine** (shine reads as plastic).
- Sun slightly dimmer so bright walls keep their brushstrokes.
- Shade tinted **lavender-blue outdoors, warm lavender under roofs**, never gray.
- Lighting technology set to realistic so lamps cast real shadows.
- Don't paint shadows into textures; let the engine make them.

## Roblox limits to design around
- Reflections show **only the sky**.
- No volumetric light, no bounce light, no contact shadows. All have to be faked.
- Max texture size is 1024 px.
- Glowing parts don't light their surroundings.
