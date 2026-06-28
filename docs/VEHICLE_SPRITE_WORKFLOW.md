# Vehicle Sprite Workflow

從 idle 到所有動作狀態的完整生成流程。每個動作狀態重複 Step 2–3。

---

## Step 1 — Style Reference（整個載具只做一次）

```
view_image [風格參考圖路徑]

Use the image just shown as a style-only reference.
Use it only for pixel density, edge sharpness, color mood, readability, and overall cozy indie pixel-art style.
Do not copy its subject, pose, layout, character, vehicle, background, or composition.
```

---

## Step 2 — Pipeline Setup（每個動作狀態各做一次）

貼入 `docs/VEHICLE_SPRITE_PIPELINE.md` 的完整文字，替換 `{ACTION}`、`{VEHICLE_ID}`。
等待 Codex 回覆 **Acknowledge only**。

---

## Step 3 — Generate（每個動作狀態各做一次）

在**同一則訊息**中：

1. `make_layout_guide.py`（指定正確 rows × cols）
2. `view_image` 顯示 layout guide
3. 貼入 prompt（見下方 Universal Prompt）

---

## Universal Prompt Template

替換 `{VEHICLE_ID}`、`{VEHICLE_NAME}`、`{ROWS}×{COLS}`、`{FRAME_COUNT}`、`{ACTION}`、`{SUBJECT}`、`{ANIMATION}` 後使用。

```
Before generating, run make_layout_guide.py to create a {ROWS} rows × {COLS} columns layout guide for this sheet.
Then call view_image on the generated layout guide to make it visible to image_gen.

Use the layout guide image just shown as a layout-only reference.
Use it only to understand the rows, columns, equal invisible frame slots, centering, spacing, and safe padding.

Do not reproduce the guide:
no visible boxes, no safe-area rectangles, no center marks, no labels, no borders, no guide background.

The final sprite sheet must contain only the sprite frames on a solid flat #FF00FF background.

Output base path:
assets/sprites/vehicles/{VEHICLE_ID}/{ACTION}/

Frame output path:
assets/sprites/vehicles/{VEHICLE_ID}/{ACTION}/frames/

Use $generate2dsprite to create a {ROWS} rows × {COLS} columns {ACTION} animation sprite sheet for {VEHICLE_NAME}.

Asset type: prop

Sheet:
Exactly {ROWS} rows × {COLS} columns, {FRAME_COUNT} equal cells total.
This is one coherent {ACTION} animation.
Read frames left to right across the first row, then continue left to right across the second row.

Use the style reference image already shown as style-only reference.
Use the layout guide image already shown as layout-only reference.
Do not reproduce the layout guide.

Subject:
{SUBJECT}

Only show the vehicle and the survivor.
Do not include water, waterline, splash, ripple, foam, mist, smoke, dust, detached FX, or environmental scenery.
Do not include any magenta-colored or purple-colored decorative details such as berries, flowers, or dots anywhere on the sprite.

View:
Strict 2D orthographic side view.
Right-facing.
No top-down view.
No isometric view.
No visible top plane.
No perspective distortion.

Style:
pixel_art.
MANDATORY: bold chunky black outlines, minimum 5–8 pixels wide, on every single sprite edge — this is the defining Brackeys / classic console pixel-art outline style (think NES or Game Boy era sprites where the thick black border is the most immediately obvious visual feature). The black border must be solid, unbroken, and dramatically visible on all sides of the vehicle and all attachments. There must be zero ambiguity — if you are uncertain whether the outline is thick enough, make it thicker. Hard pixel edges only. Zero anti-aliasing. Zero sub-pixel blending. No soft or thin edges anywhere.
Low pixel-count design with large readable pixel clusters.
Render at high native resolution.
Clean hard-edge pixel rendering.
Crisp silhouettes.
Fully opaque hard pixel edges.
No anti-aliased edges.
No semi-transparent edge pixels.
No magenta spill.
Readable cozy indie game asset.
Simple symbolic details.
Controlled rich colors.

The vehicle silhouette should fill approximately 75%–82% of the cell width and 65%–72% of the cell height.
Do not produce a tiny vehicle with excessive empty margin.
Keep the vehicle large, readable, and safely inside the cell.

Animation:
{ANIMATION}

Containment:
The entire vehicle and all attached details must fit completely inside every cell.
Leave clear magenta margin on all four sides.
No element may cross a cell edge.
Maintain the same vehicle identity, same survivor identity, same silhouette scale, and same bounding box across all frames.

Background:
Solid flat #FF00FF only.
No gradients.
No background shadows.
No texture.
No color variation.
No text.
No labels.
No UI.
No frame numbers.
No borders between cells.
```

---

## V01 Subject 固定文字

```
V-01 is a small handmade flood-survival raft built from salvaged objects.
It is also a tiny cozy secret base.

The raft has:
* a low wooden plank hull
* rope-lashed scrap frame
* salvaged plastic bottles and containers attached beneath the hull for flotation
* a patched multi-color tarp canopy
* one warm orange lantern
* one backpack or storage bag
* one survivor wearing a yellow hooded rain jacket
* one paddle resting naturally in the survivor's hands

The raft should feel improvised, fragile, warm, personal, and readable.
It is not a polished boat, canoe, fantasy boat, motorboat, or houseboat.
```

---

## V01 Animation 段落

### idle（2×4，8 frames）

```
Subtle seamless idle loop.

Frame 1: Neutral idle pose.
Frame 2: Very small upward bob.
Frame 3: Highest point of the idle bob. Canopy cloth sways slightly. Lantern swings subtly.
Frame 4: Beginning to settle.
Frame 5: Lowest point of the idle bob. Survivor posture shifts slightly.
Frame 6: Returning upward.
Frame 7: Almost back to neutral.
Frame 8: Matches Frame 1 for a seamless loop.

Motion should remain extremely subtle.
The raft body is the primary moving unit.
Canopy, lantern, and survivor movements are secondary.
Do not exaggerate motion.
```

### paddle（2×4，8 frames）

_待補，生成前在此填入。_

### jump（2×4，8 frames）

_待補，生成前在此填入。_

### impact（2×2，4 frames）

_待補，生成前在此填入。_

### recover（2×2，4 frames）

_待補，生成前在此填入。_
