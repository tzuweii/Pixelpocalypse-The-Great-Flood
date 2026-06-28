# Vehicle Sprite Pipeline

Canonical pipeline text for all vehicle sprite generations.
Paste as **Step 1** to Codex before generating. Wait for "Acknowledge only" before proceeding.

Replace `{ACTION}`, `{VEHICLE_ID}`, and `{ACTION-SPECIFIC ALIGNMENT RULE}` with the actual values each time.
Action-specific alignment rules are listed at the bottom of this file.

---

```
Pipeline setup only. Do not generate anything yet.

Use these pipeline requirements for the next {VEHICLE_ID} {ACTION} sprite generation:

Output base path:
assets/sprites/vehicles/{VEHICLE_ID}/{ACTION}/

Frame output path:
assets/sprites/vehicles/{VEHICLE_ID}/{ACTION}/frames/

Output filename prefix: {ACTION}
Name each extracted frame as {ACTION}-01.png, {ACTION}-02.png ... in order.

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

{ACTION-SPECIFIC ALIGNMENT RULE}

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

## Action-Specific Alignment Rules

替換上方 pipeline 中的 `{ACTION-SPECIFIC ALIGNMENT RULE}`。

### idle

```
Action-specific alignment rule for idle:

This is an idle loop. Keep the raft hull position fully stable across all frames.
Use the raft body, hull base, and fixed hull center as the alignment reference.
Force all hull bases onto the same shared Y baseline.
Only secondary details (canopy cloth, lantern, survivor breathing) may move within the frame.
```

### paddle

```
Action-specific alignment rule for paddle:

This is a paddling action, not a jump.
Keep the raft hull position stable across frames.
Use the raft body, hull base, and fixed hull center as the alignment reference.
Only the survivor, paddle, canopy cloth, and lantern may move.
Do not allow the whole raft to drift left, right, up, or down unintentionally.
```

### jump

```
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
```

### impact

```
Action-specific alignment rule for impact:

This is an impact/collision reaction.
Keep the raft's horizontal position stable across all frames.
Allow slight vertical drop or recoil motion — do not force all hull bases onto the same baseline.
Remove only unintentional left-right jitter.
Record vertical offsets per frame in pipeline-meta.json.
```

### recover

```
Action-specific alignment rule for recover:

This is a recovery action returning to idle position.
Keep the raft's horizontal position stable across all frames.
Allow gradual vertical return motion — do not force all hull bases onto the same baseline.
Remove only unintentional left-right jitter.
Record vertical offsets per frame in pipeline-meta.json.
```
