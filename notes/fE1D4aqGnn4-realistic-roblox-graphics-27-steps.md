# Make the most REALISTIC Roblox games with AI: 27 steps

- **Video:** https://www.youtube.com/watch?v=fE1D4aqGnn4 (11:44, 2026-11-27)
- **Topics:** lighting, PBR materials, sky, post-processing, environment art, Blender → Roblox
- **Transcript:** [`transcripts/fE1D4aqGnn4.txt`](../transcripts/fE1D4aqGnn4.txt)

## Summary

The creator starts a GTA-style roleplay game set in Tokyo (Shibuya crossing). The map was made by Claude in Blender: 368 pieces, 270,000 triangles. The video takes it from the plain import ("giving 2008") to near-photoreal in 27 separate steps. Each step is its own switch, so you can apply them one at a time. Every step comes with the exact sentence to give your AI.

## The steps

### Fixing the import
| # | Step | What it does | Tell your AI |
|---|---|---|---|
| 1 | **Render fidelity** | From far away Roblox simplifies big meshes. The road paint is one huge mesh, so it thins out and the sky shows through (the crosswalks looked cyan). | "Set render fidelity to Precise on every part of the map." |

### Materials (PBR)
| # | Step | What it does | Tell your AI |
|---|---|---|---|
| 2 | **Color maps** | The picture on a surface (bricks, concrete, paint). Without it every wall is one flat color. | "Give every material its color map through a SurfaceAppearance." |
| 3 | **Normal maps** | Fake small bumps (tile edges, panel joints) by bending light, so flat walls stop looking like plastic. | "Add a normal map to every textured surface." |
| 4 | **Roughness + metalness** | How shiny a surface is and whether it's metal. **Does nothing on its own.** See step 5. | "Add roughness and metalness maps to every material." |
| 5 | **Environment light** | Lets every surface reflect the sky. Roblox defaults it to 0, which is why step 4 showed no change. | "Set EnvironmentDiffuseScale and EnvironmentSpecularScale to 1." |
| 6 | **Real scans** | Real asphalt/concrete photos with all their maps. Dirt, cracks and variation sell realism. Sources: ambientCG and Poly Haven (CC0). | "Swap the road, sidewalk and wall textures for CC0 scans from ambientCG or Poly Haven with all their maps." |
| 7 | **A rougher road** | When a scan is shrunk 8× to tile, its bumps average out to flat and the road looks soft. | "If a normal map is flat, rebuild it from a height map at the size it's used." |

> **License warning (Megascans):** Megascans are free on Fab for any engine, but to use them in Roblox you upload them, and anyone with the asset ID could reuse them. That can conflict with the license. Turn asset privacy on or ask Epic first. CC0 scans don't have this problem.

### Sun, sky and air
| # | Step | What it does | Tell your AI |
|---|---|---|---|
| 8 | **Golden sun** | Roblox has no date, only `ClockTime` and `GeographicLatitude`. A low sun gives warm light and long shadows. | "Move the clock and the latitude until the sun sits low where it casts the best shadows." |
| 9 | **Your own sky** | The default sky stays midday blue at any time, and since light comes off the sky the city goes cold. Even a simple warm gradient beats the default. | "Give Roblox your own sky, a warm gradient at sunset." |
| 9b | **Painted sky with real clouds** | Made with Nano Banana. Prompt: *"A 360 panorama of only the sky at golden hour, the horizon dead level, the sun right in the middle, no buildings."* "Golden cumulus" and "after rain" looked most real (8 skies tried). Turn Roblox's 3D clouds **off** under a painted sky. | "Turn the panorama into Roblox's six sky faces with its sun where the real sun is." |
| 10 | **Atmosphere** | Haze that thickens with distance makes the city feel huge. | "Add an Atmosphere, a light haze in the sunset's color." |
| 11 | **Skyline** | Streets ending in empty sky kill the scale. Put far buildings out in the haze. | "Put a far skyline in the haze so no street ends in empty sky." |

### Shadows and bounce light
| # | Step | What it does | Tell your AI |
|---|---|---|---|
| 12 | **Sharper shadows** | Default shadows are blurry, while real sun shadows are crisp. | "Set ShadowSoftness to 0.2." |
| 13 | **Light parts (fake bounce)** | Roblox has no bounce light, so shade goes black. Fake it with invisible lights. | "Add soft invisible lights in the shaded streets with no shadows to fake bounce light." |
| 14 | **Contact shadows (AO bake)** | It should get darker where a wall meets the ground. Roblox doesn't do this, so bake it in Blender. | "Bake ambient occlusion from the whole map in Blender, then lay it on the ground in Roblox." |

Lighting tech: realistic vs soft lighting look almost the same outdoors. For seasons, move the latitude and the sunset time.

### Detail that makes your brain say "that's real"
| # | Step | Tell your AI |
|---|---|---|
| 15 | **Rounded edges.** No real corner is razor sharp, and bevels catch light. | "Bevel every hard edge 2.5 cm in Blender, then reimport the meshes." |
| 16 | **Grime.** Clean looks fake. Keep it light for Tokyo. | "Add light grime: dirt at the feet of the walls, rain streaks, road patches, manholes, oil and worn paint." |
| 17 | **Every building its own shade.** One gray on a whole block looks fake. | "Give every building its own shade of each wall material." |
| 18 | **Trees.** Blobs become a crown of leaf cards around the old blob. | "Rebuild the trees as crowns of leaf cards around the old blobs." |
| 19 | **Street furniture (biggest single win).** Guard rails, poles with wires, lamps, traffic lights, vending machines, built in Blender at real size. A script reads the ground to place them, each with a soft shadow. | "Build Tokyo street props in Blender at real size, then line the curbs with them with gaps at the crossings." (The first try put every guard rail in twice.) |
| 20 | **Wet floor.** A wet street mirrors the sky and lights. | "Make the floor wet: a wet asphalt scan, puddles where the road sags, water in the joints." |
| 21 | **A bit of gloss** | "Make the walls a little glossier and the metals smoother." |
| 22 | **Glass.** Very reflective glass looked weird because Roblox only reflects the sky, so every window showed the same sky. Use darker and glossier glass that stays see-through so the shop interiors show. | "Make the glass darker and glossier, but keep it see-through." |
| 23 | **Glowing signs.** Glowing signs don't light the street in Roblox, so put real lights in front of big screens. At 100% they blew out. | "Make the signs glow at 55% and put real lights in front of the big screens." |

### Camera and finish
| # | Step | Tell your AI |
|---|---|---|
| 24 | **Bloom, then SunRays, then a light ColorCorrection grade** | "Add bloom, sun rays and a light color grade." |
| 25 | **Depth of field.** Only renders on high graphics settings. | "Add depth of field focused on what the camera looks at, with no blur up close." |
| 26 | **Wind and dust** in the sunlight sell depth. | "Add wind with dust floating in the sunlight." |
| 27 | **The edit.** Roblox has no motion blur or film grain, so add those plus a soft vignette in the video edit. City sounds (hum, cars, crossing signal) were generated with code. Rain is one more switch. | (done in video editing) |

## What Roblox can't do (and the fakes)
- Reflects **only the sky**, not the city or signs. Fake it with darker glossy glass and a wet floor.
- No real volumetric light. Fake it with dust particles and SunRays.
- No bounce light. Fake it with invisible light parts.
- No contact shadows. Fake them with an AO bake from Blender.
- Textures max out at **1024 px**.

## Resources
- [ambientCG](https://ambientcg.com) and [Poly Haven](https://polyhaven.com): free CC0 scans
- Related: [stylized maps video](uwIY2SN4zoI-ai-stylized-3d-maps-desert-town.md)
