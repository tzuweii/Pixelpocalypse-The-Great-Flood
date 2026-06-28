# V01 Shelter Boat — Codex Prompts

每個動作狀態各有一個完整貼上區塊（Pipeline + Prompt 合併）。

## 使用流程

1. **Step 1（整個載具只做一次）**：`view_image` 風格參考圖，貼上 style-only 說明
2. **Step 2+3（每個動作各做一次）**：找到對應動作區塊，完整複製貼到 Codex，等待生成完成

---

## Step 1 — Style Reference

```
view_image [風格參考圖路徑]

Use the image just shown as a style-only reference.
Use it only for pixel density, edge sharpness, color mood, readability, and overall cozy indie pixel-art style.
Do not copy its subject, pose, layout, character, vehicle, background, or composition.
```

---

## idle（2×4，8 frames）

```
Pipeline setup only. Do not generate anything yet.

Use these pipeline requirements for the next V01 idle sprite generation:

Output base path:
assets/sprites/vehicles/v01_shelter_boat/idle/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/idle/frames/

Output filename prefix: idle
Name each extracted frame as idle-01.png, idle-02.png ... idle-08.png in order.

Output canvas size: exactly 512×512 pixels per frame.
If the native source cell is smaller than 512×512, pad with transparent pixels to reach 512×512.
Center the sprite content within the 512×512 canvas.
Do not crop or resize the sprite content — only adjust the canvas size.
Do not downscale sprite content for any reason.

Preserve native source resolution for extracted PNG frames.
Do not reduce sprite scale during cleanup, extraction, alignment, or export.

Keep every frame PNG exactly 512×512 pixels.
Transparent pixels outside the sprite area are allowed and expected.

Do not crop final frame PNGs to tight bounding boxes.
Do not resize final frame PNGs to smaller engine cells.
Do not downscale for any reason.

Use shared anchor, shared baseline, and shared bounding box for placement consistency.
Do not use shared bounding box to crop or shrink the final frame canvas.
Do not rescale each frame independently.
Do not center each frame independently by its own tight content box.
Only reposition frames within the shared 512×512 canvas.

Use the vehicle hull as the primary alignment anchor.
Use the hull base as the vertical baseline reference — this must be a single shared Y position computed once from all frames, then applied identically to every frame across all rows.
Use the fixed hull center as the horizontal anchor reference.
Do not use moving details (lantern, paddle tip, canopy edge, rope tip, etc.) as alignment anchors.

If the hull base or hull center cannot be reliably detected in any frame, fall back to using the center of the largest opaque component as the alignment anchor for all frames in this action.
Do not mix different anchor strategies between frames.
Do not skip any frame.
Do not silently change the anchor strategy per frame.
Record the chosen anchor strategy and any fallback reason in pipeline-meta.json.

Action-specific alignment rule for idle:
This is an idle loop. Keep the raft hull position fully stable across all frames.
Use the raft body, hull base, and fixed hull center as the alignment reference.
Force all hull bases onto the same shared Y baseline.
Only secondary details (canopy cloth, lantern, survivor breathing) may move within the frame.

Confirm shared_scale is actively applied during frame extraction, not just recorded in metadata.
If the current pipeline does not support active shared_scale, implement it before rebuilding the frames.

If any scaling is required at all, use only integer-factor nearest-neighbor upscaling.
Preferred scale factor: 1x, meaning no scaling.
Only upscale if explicitly needed for alignment.
Never downscale for any reason.

Never use bilinear, bicubic, Lanczos, antialiasing, smoothing, feathering, or palette reduction.

Chroma-key cleanup: remove all pixels where R > 80, G < 50, B > 70 and alpha > 10.
This covers pure magenta #FF00FF and darker purple/violet anti-aliased edge variants.
Apply this cleanup before frame extraction.

Acknowledge these pipeline requirements only.
Wait for my next message before generating.
```

---

待 Codex Acknowledge 後，貼以下 prompt：

```
Before generating, run make_layout_guide.py to create a 2 rows × 4 columns layout guide for this sheet.
Then call view_image on the generated layout guide to make it visible to image_gen.

Use the layout guide image just shown as a layout-only reference.
Use it only to understand the rows, columns, equal invisible frame slots, centering, spacing, and safe padding.

Do not reproduce the guide:
no visible boxes, no safe-area rectangles, no center marks, no labels, no borders, no guide background.

The final sprite sheet must contain only the raft sprite frames on a solid flat #FF00FF background.

Output base path:
assets/sprites/vehicles/v01_shelter_boat/idle/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/idle/frames/

Use $generate2dsprite to create a 2 rows × 4 columns loop idle animation sprite sheet for V-01, a small handmade flood-survival raft.

Asset type: prop

Sheet:
Exactly 2 rows × 4 columns, 8 equal cells total.
This is one coherent idle animation loop.
Read frames left to right across the first row, then continue left to right across the second row.

Use the style reference image already shown as style-only reference.
Use the layout guide image already shown as layout-only reference.
Do not reproduce the layout guide.

Subject:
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

Only show the raft and the survivor.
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
MANDATORY: bold chunky black outlines, minimum 5–8 pixels wide, on every single sprite edge — this is the defining Brackeys / classic console pixel-art outline style (think NES or Game Boy era sprites where the thick black border is the most immediately obvious visual feature). The black border must be solid, unbroken, and dramatically visible on all sides of the raft, figure, canopy, oar, lantern, and all attachments. There must be zero ambiguity — if you are uncertain whether the outline is thick enough, make it thicker. Hard pixel edges only. Zero anti-aliasing. Zero sub-pixel blending. No soft or thin edges anywhere.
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

The raft silhouette including the canopy should fill approximately 75%–82% of the cell width and 65%–72% of the cell height.
Do not produce a tiny raft with excessive empty margin.
Keep the raft large, readable, and safely inside the cell.

Animation:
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

Containment:
The entire raft, survivor, paddle, canopy, lantern, ropes, backpack, and all attached details must fit completely inside every cell.
Leave clear magenta margin on all four sides.
No element may cross a cell edge.
Maintain the same raft identity, same survivor identity, same silhouette scale, and same bounding box across all frames.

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

## paddle（2×4，8 frames）

```
Pipeline setup only. Do not generate anything yet.

Use these pipeline requirements for the next V01 paddle sprite generation:

Output base path:
assets/sprites/vehicles/v01_shelter_boat/paddle/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/paddle/frames/

Output filename prefix: paddle
Name each extracted frame as paddle-01.png, paddle-02.png ... paddle-08.png in order.

Output canvas size: exactly 512×512 pixels per frame.
If the native source cell is smaller than 512×512, pad with transparent pixels to reach 512×512.
Center the sprite content within the 512×512 canvas.
Do not crop or resize the sprite content — only adjust the canvas size.
Do not downscale sprite content for any reason.

Preserve native source resolution for extracted PNG frames.
Do not reduce sprite scale during cleanup, extraction, alignment, or export.

Keep every frame PNG exactly 512×512 pixels.
Transparent pixels outside the sprite area are allowed and expected.

Do not crop final frame PNGs to tight bounding boxes.
Do not resize final frame PNGs to smaller engine cells.
Do not downscale for any reason.

Use shared anchor, shared baseline, and shared bounding box for placement consistency.
Do not use shared bounding box to crop or shrink the final frame canvas.
Do not rescale each frame independently.
Do not center each frame independently by its own tight content box.
Only reposition frames within the shared 512×512 canvas.

Use the vehicle hull as the primary alignment anchor.
Use the hull base as the vertical baseline reference — this must be a single shared Y position computed once from all frames, then applied identically to every frame across all rows.
Use the fixed hull center as the horizontal anchor reference.
Do not use moving details (lantern, paddle tip, canopy edge, rope tip, etc.) as alignment anchors.

If the hull base or hull center cannot be reliably detected in any frame, fall back to using the center of the largest opaque component as the alignment anchor for all frames in this action.
Do not mix different anchor strategies between frames.
Do not skip any frame.
Do not silently change the anchor strategy per frame.
Record the chosen anchor strategy and any fallback reason in pipeline-meta.json.

Action-specific alignment rule for paddle:
This is a paddling action, not a jump.
Keep the raft hull position stable across frames.
Use the raft body, hull base, and fixed hull center as the alignment reference.
Only the survivor, paddle, canopy cloth, and lantern may move.
Do not allow the whole raft to drift left, right, up, or down unintentionally.

Confirm shared_scale is actively applied during frame extraction, not just recorded in metadata.
If the current pipeline does not support active shared_scale, implement it before rebuilding the frames.

If any scaling is required at all, use only integer-factor nearest-neighbor upscaling.
Preferred scale factor: 1x, meaning no scaling.
Only upscale if explicitly needed for alignment.
Never downscale for any reason.

Never use bilinear, bicubic, Lanczos, antialiasing, smoothing, feathering, or palette reduction.

Chroma-key cleanup: remove all pixels where R > 80, G < 50, B > 70 and alpha > 10.
This covers pure magenta #FF00FF and darker purple/violet anti-aliased edge variants.
Apply this cleanup before frame extraction.

Acknowledge these pipeline requirements only.
Wait for my next message before generating.
```

---

待 Codex Acknowledge 後，貼以下 prompt：

```
Before generating, run make_layout_guide.py to create a 2 rows × 4 columns layout guide for this sheet.
Then call view_image on the generated layout guide to make it visible to image_gen.

Use the layout guide image just shown as a layout-only reference.
Use it only to understand the rows, columns, equal invisible frame slots, centering, spacing, and safe padding.

Do not reproduce the guide:
no visible boxes, no safe-area rectangles, no center marks, no labels, no borders, no guide background.

The final sprite sheet must contain only the raft sprite frames on a solid flat #FF00FF background.

Output base path:
assets/sprites/vehicles/v01_shelter_boat/paddle/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/paddle/frames/

Use $generate2dsprite to create a 2 rows × 4 columns paddle animation sprite sheet for V-01, a small handmade flood-survival raft.

Asset type: prop

Sheet:
Exactly 2 rows × 4 columns, 8 equal cells total.
This is one coherent paddle animation.
Read frames left to right across the first row, then continue left to right across the second row.

Use the style reference image already shown as style-only reference.
Use the layout guide image already shown as layout-only reference.
Do not reproduce the layout guide.

Subject:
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

Only show the raft and the survivor.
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
MANDATORY: bold chunky black outlines, minimum 5–8 pixels wide, on every single sprite edge — this is the defining Brackeys / classic console pixel-art outline style (think NES or Game Boy era sprites where the thick black border is the most immediately obvious visual feature). The black border must be solid, unbroken, and dramatically visible on all sides of the raft, figure, canopy, oar, lantern, and all attachments. There must be zero ambiguity — if you are uncertain whether the outline is thick enough, make it thicker. Hard pixel edges only. Zero anti-aliasing. Zero sub-pixel blending. No soft or thin edges anywhere.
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

The raft silhouette including the canopy should fill approximately 75%–82% of the cell width and 65%–72% of the cell height.
Do not produce a tiny raft with excessive empty margin.
Keep the raft large, readable, and safely inside the cell.

Animation:
Active paddling loop. The survivor actively strokes the paddle through the water.

Frame 1: Paddle raised and angled forward, ready to enter the water.
Frame 2: Paddle blade enters the water near the front of the raft.
Frame 3: Full stroke — paddle pushing through the water, survivor leaning slightly into the stroke.
Frame 4: Stroke midpoint — paddle vertical, maximum effort.
Frame 5: Stroke end — paddle pulling back near the rear, survivor leaning back slightly.
Frame 6: Paddle lifted clear of the water, trailing a suggestion of motion.
Frame 7: Paddle swung forward overhead to reset.
Frame 8: Matches Frame 1 for a seamless loop.

The raft hull remains stable throughout — only the survivor and paddle move.
Motion should feel purposeful and rhythmic, not frantic.

Containment:
The entire raft, survivor, paddle, canopy, lantern, ropes, backpack, and all attached details must fit completely inside every cell.
Leave clear magenta margin on all four sides.
No element may cross a cell edge.
Maintain the same raft identity, same survivor identity, same silhouette scale, and same bounding box across all frames.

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

## jump（2×4，8 frames）

```
Pipeline setup only. Do not generate anything yet.

Use these pipeline requirements for the next V01 jump sprite generation:

Output base path:
assets/sprites/vehicles/v01_shelter_boat/jump/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/jump/frames/

Output filename prefix: jump
Name each extracted frame as jump-01.png, jump-02.png ... jump-08.png in order.

Output canvas size: exactly 512×512 pixels per frame.
If the native source cell is smaller than 512×512, pad with transparent pixels to reach 512×512.
Center the sprite content within the 512×512 canvas.
Do not crop or resize the sprite content — only adjust the canvas size.
Do not downscale sprite content for any reason.

Preserve native source resolution for extracted PNG frames.
Do not reduce sprite scale during cleanup, extraction, alignment, or export.

Keep every frame PNG exactly 512×512 pixels.
Transparent pixels outside the sprite area are allowed and expected.

Do not crop final frame PNGs to tight bounding boxes.
Do not resize final frame PNGs to smaller engine cells.
Do not downscale for any reason.

Use shared anchor, shared baseline, and shared bounding box for placement consistency.
Do not use shared bounding box to crop or shrink the final frame canvas.
Do not rescale each frame independently.
Do not center each frame independently by its own tight content box.
Only reposition frames within the shared 512×512 canvas.

Use the vehicle hull as the primary alignment anchor.
Use the fixed hull center as the horizontal anchor reference.
Do not use moving details (lantern, paddle tip, canopy edge, rope tip, etc.) as alignment anchors.

If the hull base or hull center cannot be reliably detected in any frame, fall back to using the center of the largest opaque component as the alignment anchor for all frames in this action.
Do not mix different anchor strategies between frames.
Do not skip any frame.
Do not silently change the anchor strategy per frame.
Record the chosen anchor strategy and any fallback reason in pipeline-meta.json.

Action-specific alignment rule for jump:
This is a jump action.
Do not remove the intentional vertical jump motion.

Keep the raft's horizontal position stable across all frames.
Keep the same sprite scale across all frames.
Do not rescale frames independently.
Do not center each frame independently.

Allow intentional vertical motion of the whole raft according to the jump arc.
Use a consistent horizontal anchor based on the hull center.
Use the hull base to measure the jump arc, but do not force all hull bases onto the same baseline.

Record intentional vertical offsets per frame in pipeline-meta.json.
Remove only unintentional left-right jitter and accidental frame-to-frame wobble.
Do not flatten the jump arc.

Confirm shared_scale is actively applied during frame extraction, not just recorded in metadata.
If the current pipeline does not support active shared_scale, implement it before rebuilding the frames.

If any scaling is required at all, use only integer-factor nearest-neighbor upscaling.
Preferred scale factor: 1x, meaning no scaling.
Only upscale if explicitly needed for alignment.
Never downscale for any reason.

Never use bilinear, bicubic, Lanczos, antialiasing, smoothing, feathering, or palette reduction.

Chroma-key cleanup: remove all pixels where R > 80, G < 50, B > 70 and alpha > 10.
This covers pure magenta #FF00FF and darker purple/violet anti-aliased edge variants.
Apply this cleanup before frame extraction.

Acknowledge these pipeline requirements only.
Wait for my next message before generating.
```

---

待 Codex Acknowledge 後，貼以下 prompt：

```
Before generating, run make_layout_guide.py to create a 2 rows × 4 columns layout guide for this sheet.
Then call view_image on the generated layout guide to make it visible to image_gen.

Use the layout guide image just shown as a layout-only reference.
Use it only to understand the rows, columns, equal invisible frame slots, centering, spacing, and safe padding.

Do not reproduce the guide:
no visible boxes, no safe-area rectangles, no center marks, no labels, no borders, no guide background.

The final sprite sheet must contain only the raft sprite frames on a solid flat #FF00FF background.

Output base path:
assets/sprites/vehicles/v01_shelter_boat/jump/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/jump/frames/

Use $generate2dsprite to create a 2 rows × 4 columns jump animation sprite sheet for V-01, a small handmade flood-survival raft.

Asset type: prop

Sheet:
Exactly 2 rows × 4 columns, 8 equal cells total.
This is one coherent jump animation. Do not loop — this is a one-shot arc.
Read frames left to right across the first row, then continue left to right across the second row.

Use the style reference image already shown as style-only reference.
Use the layout guide image already shown as layout-only reference.
Do not reproduce the layout guide.

Subject:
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

Only show the raft and the survivor.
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
MANDATORY: bold chunky black outlines, minimum 5–8 pixels wide, on every single sprite edge — this is the defining Brackeys / classic console pixel-art outline style (think NES or Game Boy era sprites where the thick black border is the most immediately obvious visual feature). The black border must be solid, unbroken, and dramatically visible on all sides of the raft, figure, canopy, oar, lantern, and all attachments. There must be zero ambiguity — if you are uncertain whether the outline is thick enough, make it thicker. Hard pixel edges only. Zero anti-aliasing. Zero sub-pixel blending. No soft or thin edges anywhere.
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

The raft silhouette including the canopy should fill approximately 75%–82% of the cell width and 65%–72% of the cell height.
Do not produce a tiny raft with excessive empty margin.
Keep the raft large, readable, and safely inside the cell.

Animation:
One-shot jump arc. The entire raft lifts off, rises, then descends. Do not loop.

Frame 1: Raft at rest, slightly crouched — anticipation before launch.
Frame 2: Launch — raft beginning to rise, survivor bracing.
Frame 3: Rising — raft clearly above its resting position.
Frame 4: Peak — raft at highest point, canopy billowing slightly upward.
Frame 5: Beginning to descend — raft starting to fall.
Frame 6: Descending — raft noticeably lower, survivor tensed for landing.
Frame 7: Just before landing — raft nearly back at rest level.
Frame 8: Landing — raft back at resting position, slight impact compression.

The raft moves as a whole unit vertically. Horizontal position stays fixed.
Canopy and lantern may react slightly to the motion but stay attached.

Containment:
The entire raft, survivor, paddle, canopy, lantern, ropes, backpack, and all attached details must fit completely inside every cell.
Leave clear magenta margin on all four sides.
No element may cross a cell edge.
Maintain the same raft identity, same survivor identity, and same sprite scale across all frames.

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

## impact（2×2，4 frames）

```
Pipeline setup only. Do not generate anything yet.

Use these pipeline requirements for the next V01 impact sprite generation:

Output base path:
assets/sprites/vehicles/v01_shelter_boat/impact/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/impact/frames/

Output filename prefix: impact
Name each extracted frame as impact-01.png, impact-02.png ... impact-04.png in order.

Output canvas size: exactly 512×512 pixels per frame.
If the native source cell is smaller than 512×512, pad with transparent pixels to reach 512×512.
Center the sprite content within the 512×512 canvas.
Do not crop or resize the sprite content — only adjust the canvas size.
Do not downscale sprite content for any reason.

Preserve native source resolution for extracted PNG frames.
Do not reduce sprite scale during cleanup, extraction, alignment, or export.

Keep every frame PNG exactly 512×512 pixels.
Transparent pixels outside the sprite area are allowed and expected.

Do not crop final frame PNGs to tight bounding boxes.
Do not resize final frame PNGs to smaller engine cells.
Do not downscale for any reason.

Use shared anchor, shared baseline, and shared bounding box for placement consistency.
Do not use shared bounding box to crop or shrink the final frame canvas.
Do not rescale each frame independently.
Do not center each frame independently by its own tight content box.
Only reposition frames within the shared 512×512 canvas.

Use the vehicle hull as the primary alignment anchor.
Use the fixed hull center as the horizontal anchor reference.
Do not use moving details as alignment anchors.

If the hull base or hull center cannot be reliably detected in any frame, fall back to using the center of the largest opaque component as the alignment anchor for all frames in this action.
Do not mix different anchor strategies between frames.
Do not skip any frame.
Do not silently change the anchor strategy per frame.
Record the chosen anchor strategy and any fallback reason in pipeline-meta.json.

Action-specific alignment rule for impact:
This is an impact/collision reaction.
Keep the raft's horizontal position stable across all frames.
Allow slight vertical drop or recoil motion — do not force all hull bases onto the same baseline.
Remove only unintentional left-right jitter.
Record vertical offsets per frame in pipeline-meta.json.

Confirm shared_scale is actively applied during frame extraction, not just recorded in metadata.
If the current pipeline does not support active shared_scale, implement it before rebuilding the frames.

If any scaling is required at all, use only integer-factor nearest-neighbor upscaling.
Preferred scale factor: 1x, meaning no scaling.
Only upscale if explicitly needed for alignment.
Never downscale for any reason.

Never use bilinear, bicubic, Lanczos, antialiasing, smoothing, feathering, or palette reduction.

Chroma-key cleanup: remove all pixels where R > 80, G < 50, B > 70 and alpha > 10.
This covers pure magenta #FF00FF and darker purple/violet anti-aliased edge variants.
Apply this cleanup before frame extraction.

Acknowledge these pipeline requirements only.
Wait for my next message before generating.
```

---

待 Codex Acknowledge 後，貼以下 prompt：

```
Before generating, run make_layout_guide.py to create a 2 rows × 2 columns layout guide for this sheet.
Then call view_image on the generated layout guide to make it visible to image_gen.

Use the layout guide image just shown as a layout-only reference.
Use it only to understand the rows, columns, equal invisible frame slots, centering, spacing, and safe padding.

Do not reproduce the guide:
no visible boxes, no safe-area rectangles, no center marks, no labels, no borders, no guide background.

The final sprite sheet must contain only the raft sprite frames on a solid flat #FF00FF background.

Output base path:
assets/sprites/vehicles/v01_shelter_boat/impact/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/impact/frames/

Use $generate2dsprite to create a 2 rows × 2 columns impact animation sprite sheet for V-01, a small handmade flood-survival raft.

Asset type: prop

Sheet:
Exactly 2 rows × 2 columns, 4 equal cells total.
This is one coherent impact reaction. Do not loop.
Read frames left to right across the first row, then continue left to right across the second row.

Use the style reference image already shown as style-only reference.
Use the layout guide image already shown as layout-only reference.
Do not reproduce the layout guide.

Subject:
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

Only show the raft and the survivor.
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
MANDATORY: bold chunky black outlines, minimum 5–8 pixels wide, on every single sprite edge — this is the defining Brackeys / classic console pixel-art outline style (think NES or Game Boy era sprites where the thick black border is the most immediately obvious visual feature). The black border must be solid, unbroken, and dramatically visible on all sides of the raft, figure, canopy, oar, lantern, and all attachments. There must be zero ambiguity — if you are uncertain whether the outline is thick enough, make it thicker. Hard pixel edges only. Zero anti-aliasing. Zero sub-pixel blending. No soft or thin edges anywhere.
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

The raft silhouette including the canopy should fill approximately 75%–82% of the cell width and 65%–72% of the cell height.
Do not produce a tiny raft with excessive empty margin.
Keep the raft large, readable, and safely inside the cell.

Animation:
One-shot impact reaction. The raft has just hit an obstacle. Do not loop.

Frame 1: Peak impact — raft jolts backward, survivor thrown forward slightly, canopy shakes.
Frame 2: Recoil — raft pushed back further, survivor bracing with arms.
Frame 3: Stagger — raft settling, survivor off-balance.
Frame 4: Held impact pose — raft at rest in the struck position, waiting for recover animation.

Horizontal position may shift slightly on impact but must not drift uncontrollably.
Vertical drop is allowed on impact frames.

Containment:
The entire raft, survivor, paddle, canopy, lantern, ropes, backpack, and all attached details must fit completely inside every cell.
Leave clear magenta margin on all four sides.
No element may cross a cell edge.
Maintain the same raft identity, same survivor identity, and same sprite scale across all frames.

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

## recover（2×2，4 frames）

```
Pipeline setup only. Do not generate anything yet.

Use these pipeline requirements for the next V01 recover sprite generation:

Output base path:
assets/sprites/vehicles/v01_shelter_boat/recover/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/recover/frames/

Output filename prefix: recover
Name each extracted frame as recover-01.png, recover-02.png ... recover-04.png in order.

Output canvas size: exactly 512×512 pixels per frame.
If the native source cell is smaller than 512×512, pad with transparent pixels to reach 512×512.
Center the sprite content within the 512×512 canvas.
Do not crop or resize the sprite content — only adjust the canvas size.
Do not downscale sprite content for any reason.

Preserve native source resolution for extracted PNG frames.
Do not reduce sprite scale during cleanup, extraction, alignment, or export.

Keep every frame PNG exactly 512×512 pixels.
Transparent pixels outside the sprite area are allowed and expected.

Do not crop final frame PNGs to tight bounding boxes.
Do not resize final frame PNGs to smaller engine cells.
Do not downscale for any reason.

Use shared anchor, shared baseline, and shared bounding box for placement consistency.
Do not use shared bounding box to crop or shrink the final frame canvas.
Do not rescale each frame independently.
Do not center each frame independently by its own tight content box.
Only reposition frames within the shared 512×512 canvas.

Use the vehicle hull as the primary alignment anchor.
Use the fixed hull center as the horizontal anchor reference.
Do not use moving details as alignment anchors.

If the hull base or hull center cannot be reliably detected in any frame, fall back to using the center of the largest opaque component as the alignment anchor for all frames in this action.
Do not mix different anchor strategies between frames.
Do not skip any frame.
Do not silently change the anchor strategy per frame.
Record the chosen anchor strategy and any fallback reason in pipeline-meta.json.

Action-specific alignment rule for recover:
This is a recovery action returning to idle position.
Keep the raft's horizontal position stable across all frames.
Allow gradual vertical return motion — do not force all hull bases onto the same baseline.
Remove only unintentional left-right jitter.
Record vertical offsets per frame in pipeline-meta.json.

Confirm shared_scale is actively applied during frame extraction, not just recorded in metadata.
If the current pipeline does not support active shared_scale, implement it before rebuilding the frames.

If any scaling is required at all, use only integer-factor nearest-neighbor upscaling.
Preferred scale factor: 1x, meaning no scaling.
Only upscale if explicitly needed for alignment.
Never downscale for any reason.

Never use bilinear, bicubic, Lanczos, antialiasing, smoothing, feathering, or palette reduction.

Chroma-key cleanup: remove all pixels where R > 80, G < 50, B > 70 and alpha > 10.
This covers pure magenta #FF00FF and darker purple/violet anti-aliased edge variants.
Apply this cleanup before frame extraction.

Acknowledge these pipeline requirements only.
Wait for my next message before generating.
```

---

待 Codex Acknowledge 後，貼以下 prompt：

```
Before generating, run make_layout_guide.py to create a 2 rows × 2 columns layout guide for this sheet.
Then call view_image on the generated layout guide to make it visible to image_gen.

Use the layout guide image just shown as a layout-only reference.
Use it only to understand the rows, columns, equal invisible frame slots, centering, spacing, and safe padding.

Do not reproduce the guide:
no visible boxes, no safe-area rectangles, no center marks, no labels, no borders, no guide background.

The final sprite sheet must contain only the raft sprite frames on a solid flat #FF00FF background.

Output base path:
assets/sprites/vehicles/v01_shelter_boat/recover/

Frame output path:
assets/sprites/vehicles/v01_shelter_boat/recover/frames/

Use $generate2dsprite to create a 2 rows × 2 columns recover animation sprite sheet for V-01, a small handmade flood-survival raft.

Asset type: prop

Sheet:
Exactly 2 rows × 2 columns, 4 equal cells total.
This is one coherent recovery animation. Do not loop.
Read frames left to right across the first row, then continue left to right across the second row.

Use the style reference image already shown as style-only reference.
Use the layout guide image already shown as layout-only reference.
Do not reproduce the layout guide.

Subject:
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

Only show the raft and the survivor.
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
MANDATORY: bold chunky black outlines, minimum 5–8 pixels wide, on every single sprite edge — this is the defining Brackeys / classic console pixel-art outline style (think NES or Game Boy era sprites where the thick black border is the most immediately obvious visual feature). The black border must be solid, unbroken, and dramatically visible on all sides of the raft, figure, canopy, oar, lantern, and all attachments. There must be zero ambiguity — if you are uncertain whether the outline is thick enough, make it thicker. Hard pixel edges only. Zero anti-aliasing. Zero sub-pixel blending. No soft or thin edges anywhere.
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

The raft silhouette including the canopy should fill approximately 75%–82% of the cell width and 65%–72% of the cell height.
Do not produce a tiny raft with excessive empty margin.
Keep the raft large, readable, and safely inside the cell.

Animation:
One-shot recovery. The raft returns from the impact state back to idle. Do not loop.

Frame 1: Starting from impact held pose — raft off-balance, survivor bracing.
Frame 2: Raft beginning to right itself, survivor straightening up.
Frame 3: Nearly recovered — raft close to idle position, survivor relaxing posture.
Frame 4: Fully recovered — raft back at idle resting position, survivor back to neutral.

Motion is a gradual return to stability. No sudden jerks.

Containment:
The entire raft, survivor, paddle, canopy, lantern, ropes, backpack, and all attached details must fit completely inside every cell.
Leave clear magenta margin on all four sides.
No element may cross a cell edge.
Maintain the same raft identity, same survivor identity, and same sprite scale across all frames.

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
