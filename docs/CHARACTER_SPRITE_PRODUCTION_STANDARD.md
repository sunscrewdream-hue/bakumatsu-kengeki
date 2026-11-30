# Character Sprite Production Standard

Version: 1.0  
Applies to: new playable and CPU fighters, sprite revisions, and handoffs  
Current implementation reference: game Ver.0.0.101

## 1. Screen and character scale

- Author gameplay for a 16:9 logical canvas of **1280 × 720 px**. Keep positions, hitboxes, and animation timing in this logical coordinate space.
- Preserve the current composition: an upright idle fighter occupies about **47% of the gameplay canvas height**, so the reference visible body height is **336 px**. The floor line is about **656 px** from the top (91% of canvas height).
- Render the canvas backing store at the displayed CSS size multiplied by the display pixel ratio. Do not enlarge a fixed 800 × 450 bitmap to fill a PC screen. Keep the logical canvas and mobile composition unchanged.
- On a 1920 × 1080 output, the reference fighter appears about **504 px high**. This is the reason new source art has a higher pixel requirement than the current sprite sheet.

## 2. Source image resolution and framing

- Use transparent, lossless **PNG** source art. Make runtime WebP files from approved sources; never treat a compressed runtime file as the source of truth.
- For a standing pose, the visible character silhouette from hair top to grounded foot must be **at least 512 px high** in the source. **1024 px high is preferred** for high-DPI displays and future scaling.
- Measure the character body separately from katana, scabbard, muzzle flash, blood, and other effects. Weapon length must not cause the character body to be scaled down.
- Keep the idle body centered on the agreed character root and put grounded soles on the common floor anchor. Record the anchor for every frame. Leave transparent safety margin around the figure and all weapon tips; no opaque pixels should be accidentally cut at atlas-cell edges.
- Do not normalize crouching, jumping, launch, or lying poses to the standing silhouette height. Preserve the anatomy and posture; align grounded feet or the documented airborne root instead.
- Keep lighting direction, camera angle, face direction, costume detail, edge treatment, and alpha cleanliness consistent across one character's set. Inspect edges on both light and dark backgrounds for halos or leftover matte color.

## 3. Required action map

Every fighter must have a manifest that maps action states to named frames. Map by action role, never by an undocumented numeric cell alone.

| Action group | Minimum authored states |
| --- | --- |
| Neutral and movement | Idle; walk contact and passing poses; run contact and passing poses |
| Guard | High, mid, and low guard; matching guard-walk poses for each stance |
| Attacks | High, mid, and low; anticipation, contact, and follow-through for each implemented strength |
| Jump | Takeoff, airborne, landing; jump attack anticipation, contact, and follow-through |
| Damage | Guard impact, hit reaction, launch/airborne fall, grounded knockdown, and 3-step get-up |
| Special interactions | Two clash poses for alternating use; weapon-specific states such as pistol ready/fire when supported |

Use distinct authored poses for animation transitions. Do not create an in-between body pose by stacking two semi-transparent full-character images; this produces a doubled/ghost silhouette. Use a real intermediate drawing or switch frames discretely.

## 4. Size and anchor measurement

For every source frame, calculate the alpha bounds and record:

- source dimensions and atlas cell (if packed)
- alpha bounding box: x, y, width, and height
- body-only visible height
- foot/root anchor in source pixels
- target body height and final render scale
- weapon-tip bounds when a blade or firearm is visible
- action, phase, and facing convention

Standing reference poses for the same fighter must render at the same 336 px logical body height, with the sole line aligned. Use per-frame measured bounds and anchors; never scale by the full transparent canvas dimensions. Attack poses may extend farther horizontally, but their body scale must stay constant.

## 5. Atlas and file rules

- Keep one source frame per transparent PNG until visual approval. Pack approved frames into an atlas only when the manifest, cell size, and padding are recorded.
- Use stable names such as `character_action_phase_source.png` and `character_action_phase.webp`.
- Include a manifest with explicit action names, atlas coordinates, alpha bounds, anchors, and runtime filename. Retire a frame from runtime only after its code references are removed; keep approved sources in Drive's source area.
- A left-facing fighter may use a horizontal flip only when the pose, weapon, and costume details remain valid when mirrored.

## 6. Review and handoff checklist

Before approving a character:

1. Build a labeled contact sheet of every frame used by the game. Mark unused cells clearly.
2. Compare idle, walk, run, guard, attack, hit, down, and get-up poses at 1280 × 720 logical size beside the existing reference fighter.
3. Measure silhouette height, floor/root alignment, weapon extent, and cell-edge safety from alpha bounds.
4. Check for floating feet, sinking feet, sudden scale jumps, cut weapons, ghosted limbs, inconsistent lighting, or missing action states.
5. Review at desktop/full-HD and mobile sizes. The canvas must retain 16:9 composition, and PC quality must come from a sufficient backing resolution and source pixels, not CSS stretching.
6. Confirm the game's action map references only approved files and frames; remove unused runtime files and stale code references.
7. Save approved sources and runtime exports to Google Drive first, update LOG, then sync only the completed runtime set and required manifest/docs to GitHub. Verify the published version and record what was visually checked.

## 7. Current Ryoma audit notes (Ver.0.0.101)

- Main sheet: 20 cells, 19 used; cell **2-2** is unused. The used upright idle and walk frames are close in visible height, but source resolution is below the new 512 px minimum.
- Guard-walk atlas blends two complete poses at 50% opacity for intermediate phases. Replace this with a real intermediate pose or discrete frame timing before using it as a standard for other fighters.
- Run images are drawn by full canvas height instead of alpha bounds. Their visible heights are about 199 px and 189 px at the 210 px logical display setting; bottom transparent gaps differ by about 5 px and 16 px. Normalize their visible bounds and sole/root anchor.
- Low-slash source is rendered with a 1.32 multiplier. Its visible bounds are about 263 × 140 logical px; review the multiplier against the 199 px reference width. Keep its low posture, and measure the body separately from the sword.
- Main-sheet cells 4-3 and 4-4 reach a cell edge. Re-pad or redraw these frames to protect the blade/foot silhouette from clipping.
- The get-up and clash frames use explicit bounds to reach approximately 210 px visible height; retain this measured-bounds method when rebuilding them at the new source resolution.

These audit notes identify current exceptions; they are not approved sizing templates for future fighters.
