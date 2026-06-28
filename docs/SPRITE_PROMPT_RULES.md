# Sprite Prompt Rules

Merged from Agent Sprite Forge [README](https://github.com/0x0funky/agent-sprite-forge/blob/main/README.md) and `prompt-rules.md`.
Use this file as the authoritative reference when writing `$generate2dsprite` prompts.

---

## System Overview

Agent Sprite Forge is a Codex-integrated workflow where the agent decides the plan, built-in image generation creates the raw visual, and deterministic local scripts post-process the result.

**Pipeline:**
1. User asks Codex for a sprite or prop.
2. Agent chooses asset type, action, sheet layout, frame count, style, and alignment strategy.
3. Built-in `image_gen` creates the raw visual asset.
4. Local Python scripts run chroma-key cleanup, despill, frame extraction, alignment, GIF/PNG export, and validation metadata.

**Outputs for a typical sprite sheet:**
`raw-sheet.png` · `raw-sheet-clean.png` · `sheet-transparent.png` · frame PNGs · `animation.gif` · `prompt-used.txt` · `pipeline-meta.json`

---

## Core Skill: `$generate2dsprite`

Use `$generate2dsprite` for animated units, playable characters, monsters, props, spell bundles, projectile/impact FX, and reference-guided variants.

**Suggested prompt forms:**
```
Use $generate2dsprite to create a 3x3 idle for an ultimate earth titan.
Use $generate2dsprite to create a side-view lightning knight attack animation.
Use $generate2dsprite to create a wizard spell bundle with cast, projectile, and impact sprites.
```

When a visual reference is involved: make the image visible first (`view_image` for local files), then say `use the image just shown as the visual reference`.

---

## Global Rules

Always keep these constraints:

- background is 100% solid flat magenta `#FF00FF`
- no gradients in the background
- no text
- no labels
- no UI
- no speech bubbles
- exact grid count only
- no borders or frames between cells
- same asset identity across frames
- same bounding box and same pixel scale across frames
- raw sprite art must come from built-in `image_gen`, not Three.js, Canvas, SVG, HTML/CSS drawing, PIL shape drawing, procedural geometry, placeholder primitives, or code-rendered screenshots

---

## Canvas & Scale Standard (Vehicle Sprites)

All vehicle sprite frames must be output at exactly **512×512 pixels**.

- Pipeline pads transparent pixels to reach 512×512 — never downscales content
- Display scale per vehicle type: small = 0.5 (256px), medium = 0.75 (384px), large = 1.0 (512px)
- Scale 0.5 is a clean integer relationship (1:2), suitable for 1080p canvas
- `V01_SCALE = 256 / 512 = 0.5` — do not change unless regenerating all frames for that vehicle

See `docs/VEHICLE_SPRITE_WORKFLOW.md` for the full SOP and `docs/VEHICLE_SPRITE_PIPELINE.md` for canonical pipeline text.

---

## Anti-Fringe Technique (Brackeys Black Outline)

When using `pixel_art` style with magenta chroma-key background, add this to the prompt to prevent magenta edge bleed after removal:

```
1–2 pixel solid black outline on all sprite edges (Brackeys pixel art style); hard pixel edges only, no anti-aliasing, no sub-pixel blending
```

**Why it works**: the black outline acts as a buffer between sprite content and magenta background. Even if chroma-key removal is slightly imprecise, black fringe is invisible on dark game backgrounds—unlike magenta fringe.

Use whenever the game background is dark or when prior generations showed visible color fringe after cleanup.

## No Water Effects on Sprite

Never include water splashes, ripples, waves, foam, or any water surface contact effects directly on the sprite sheet. Water effects are rendered separately by the game engine at runtime. Including them on the sprite increases chroma-key complexity and causes inconsistent hull anchor positions between frames.

Add to prompt:

```
No water splashes, ripples, foam, or water surface effects on the sprite. The hull bottom edge must be clean and dry — water interaction is handled by the game engine separately.
```

---

## Style Rules

Choose the art style from the user request, project context, map context, or reference:

- `pixel_art`: general sprite default for classic 2D game actors and animation sheets.
- `clean_hd`: clean hand-painted HD 2D game asset style, crisp silhouettes, smooth surfaces, low texture noise, controlled lighting, no chunky pixels.
- `pixel_inspired`: clean modern pixel-art-inspired style without 16-bit wording, heavy dithering, or noisy microtexture.
- `retro_pixel`: 16-bit pixel art or retro JRPG pixel art, only when explicitly requested.
- `map_style` or `project-native`: match the visible reference, existing game, or `$generate2dmap` selected art style.

Do not write `16-bit`, `retro JRPG`, or `chunky pixel-art` unless the user asks for that look. For clean HD map props, explicitly say `Do not make pixel art`.

---

## Reference Rules

Use these rules when the user attaches a reference, points to a local image, asks for consistency with an earlier generated image, or asks for an evolution/variant of an existing sprite:

- Make the reference image visible to built-in `image_gen` before generation. If the reference is a local file, call `view_image` first; do not assume a path string is a visual input.
- In the prompt, say `use the image just shown as the visual reference`.
- State what must stay fixed: silhouette family, palette, face/eyes, costume or markings, accessories, material language, and art style.
- State what may change: pose, animation phase, action energy, size progression, evolution traits, or FX intensity.
- For animation sheets, preserve the same character identity in every cell and only change the animation pose or effect state.
- For evolution lines, keep visible lineage markers while allowing larger silhouette, added details, or stronger colors per form.
- Keep the normal magenta-background and containment rules even when using a reference.

---

## Layout Guide Rules

Use a layout guide when the sheet needs stronger geometric control than text alone can provide:

- good fit: `3x3` and `4x4` prop packs, tileset-like atlases, fixed atlas rows, and non-directional 16-frame sequences such as casting, summoning, charging, death, or transformation
- possible fit: `3x3` large idles or showcase loops when earlier generations drift in scale, spacing, or edge safety
- risky fit: four-direction walk sheets, because guide pressure can make directional poses too centered and reduce locomotion clarity

When using a layout guide, make the guide image visible first and write:

```
Use the layout guide image just shown as a layout-only reference. Use it only to understand the rows, columns, equal invisible frame slots, centering, spacing, and safe padding. Do not reproduce the guide: no visible boxes, no safe-area rectangles, no center marks, no labels, no borders, no guide background.
```

Keep the creative prompt agent-written. The layout guide only provides geometry; it must not replace the action plan, art style, identity lock, or containment rules.

---

## Containment Rules

For any sheet mode, say this explicitly when consistency matters:

- the entire subject must fit fully inside each cell
- no body part, effect, weapon, tail, wing tip, orb, spark, or smoke trail may cross a cell edge
- leave magenta margin on all four sides
- use the same silhouette scale in every frame

If detached FX are undesirable, say:

- no floating detached effects outside the main silhouette

If detached FX are required, say:

- detached effects must remain tightly grouped near the main subject and still fit inside the cell

---

## View Rules

- `topdown`: for overworld actors and player / NPC sheets
- `side`: for projectiles, side-view units, impact FX
- `3/4`: for creature battle sprites, bosses, showcase idles, side-view spellcasters

---

## Character Style

For `player` and `npc` when the request does not specify another style:

- top-down 2D pixel art for a 16-bit RPG overworld
- 3/4 view from slightly above
- full body visible
- chunky readable pixel-art with crisp dark outlines
- enough margin for clean engine rendering

---

## Map Prop Style

For `prop` assets requested by `$generate2dmap`, match the selected map art style:

- `clean_hd`: clean hand-painted HD 2D game asset style, crisp silhouettes, smooth painted surfaces, low texture noise, controlled accent lighting, no chunky pixels.
- `pixel_inspired`: clean modern pixel-art-inspired prop, crisp readable shape, no 16-bit wording, no heavy dithering.
- `retro_pixel`: 16-bit or retro JRPG pixel-art prop, only when the map is explicitly retro pixel.

For clean HD props, use mostly front-facing top-down RPG object view: upright objects are vertical and centered, with only a small visible top face. Avoid strong isometric diagonal rotation unless requested.

---

## Creature and FX Style

For `creature`, `spell`, `projectile`, `impact`, `summon`, and `fx`:

- strong silhouette
- readable body colors or effect shape
- battle-ready or gameplay-readable pose
- avoid painterly composition drift between frames
- if humanoid, keep it clearly non-player unless the user explicitly wants a player-like unit

---

## Action Rules

### `idle`

Use:
- neutral stance
- subtle motion
- weight shift or aura pulse
- strongest idle accent before looping

Prefer:
- `2x2` for standard actors
- `3x3` for large creatures and showcase idles

### `cast`

A `2x3` cast is often the best default:
- readiness → energy gather → stronger gather → release start → release peak → settle or hold

### `attack`

For a compact attack-only sheet, describe:
- wind-up → strike → follow-through → recovery

For controllable heroes, main characters, and fixed-cell game sprites, write attack body prompts as body-only:
- no detached slash arc, no wide weapon trail, no muzzle flash, no projectile, no impact burst, no detached dust cloud
- weapon remains close enough that the body bbox stays near idle/run size
- body height and feet/bottom anchor match the accepted idle/run sheet

If the attack needs a large slash arc, sword trail, muzzle flash, or hit spark, generate it as a separate `fx`, `projectile`, or `impact` sheet and layer it in the runtime.

### `hurt`

Describe: impact → recoil → stagger → recovery

### `combat`

For a compact combined sheet:
- top-left: attack wind-up
- top-right: attack strike
- bottom-left: hurt impact
- bottom-right: hurt recovery

### `projectile`

Usually prefer `1x4` or `2x2`. Describe same projectile identity in all frames; travel direction stays consistent; shape changes are small and loopable; glow or trail stays inside the frame.

### `impact` / `explode`

Usually prefer `2x2`. Describe: ignition or contact → expansion → peak burst → fade or collapse.

### `walk` / `run` / `hover`

State the travel behavior clearly: grounded stride / hover bob / crawl / slither / mechanical glide.

---

## Sheet-Specific Rules

### Mixed-action atlas guardrail

Do not use a single raw generated sheet to pack unrelated actions.

For controllable heroes, main characters, and high-value player assets:
1. Generate each action as its own multi-row grid sheet — usually `2x2` for 4-frame, `2x3` for 6-frame, and `2x4`, `3x3`, `3x4`, or `4x4` for longer actions.
2. Keep attack/shoot/cast body animation separate from projectile, muzzle flash, slash arc, weapon trail, impact, and dust.
3. Process and visually QC each action independently for feet line, body center, scale, silhouette, and edge safety.
4. Reject a body action when the body appears more than ~10–15% smaller than idle/run because a wide FX bbox forced it to shrink.
5. Assemble a custom engine atlas only after the separate action sheets pass QC.

Allowed raw multi-row sheets:
- canonical four-direction locomotion sheets
- one continuous non-directional long action sequence
- prop packs or tileset-like atlases where each cell is intentionally a separate object
- compact low-stakes enemy combat sheets (not controllable hero production assets)

### `4x4` player sheet

- row 1: down / row 2: left / row 3: right / row 4: up
- column 1: neutral / column 2: left foot forward / column 3: neutral again / column 4: right foot forward

Do not use a layout guide by default. Try unguided first unless the previous result crossed cell edges or failed the grid shape.

### `3x3` large idle

Say: exactly 9 equal cells in a `3x3` grid; same bounding box in all 9 cells; subject fills only about 55%–65% of each cell; no edge crossing anywhere.

Use a layout guide when a previous 3x3 result has uneven spacing, inconsistent scale, or edge-touching frames.

### `4x4` non-directional action sequence

Use for casting, summoning, charging, transformation, death, and other single-action loops:
- exactly 16 equal cells in a `4x4` grid, read left-to-right across each row
- describe each phase in order, from anticipation through peak action to settle or loop return
- keep subject identity stable while allowing pose, energy, and compact attached effects to change
- use a layout guide when the action includes VFX, portals, circles, summons, or other elements that might cross cell boundaries

### `1x4` projectile

Say: exactly 4 equal cells in one row; same projectile size in every frame; only the internal energy or shape pulse changes.

---

## Bundle Prompting

When generating a bundle, write each asset prompt independently.

Good default decomposition:
- caster unit / projectile / impact
- idle / combat / walk

Do not try to force unrelated assets into one giant sheet.

---

## Quick Prompt Pattern

1. State the asset type and sheet shape
2. Describe the subject identity
3. If applicable, state the reference role and invariants
4. Describe frame-by-frame motion
5. Restate same-scale and containment rules
6. Restate magenta background and no-text rules

---

## Notes (from README)

- Best results come from prompts that clearly specify view, action, and desired motion style.
- Large creatures often work better as `3x3 idle`.
- Small spells and projectiles often work better as `1x4`, `2x2`, or `2x3`.
- Layout guides are useful for fixed-frame action sheets and prop packs, but they are not always better for compact attack sheets.
- For commercial projects, prefer original characters or IP that you control.
