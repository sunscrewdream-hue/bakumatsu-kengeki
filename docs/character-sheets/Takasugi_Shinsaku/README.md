# Takasugi Shinsaku character handoff

## Visual identity
- Officially adopted reference: `source_inputs/高杉晋作_キャラクターシート_正式採用版.png`.
- Game sprites use the reference's short tousled hair, clean-shaven face, vermilion-red haori, black kimono and hakama, leather shin guards, sandals, belt pouch, and katana. The portrait uses the same face and palette.
- Four transparent sprite atlases and a separately redrawn middle-thrust frame and one character-select portrait were generated against the official sheet and Okita's shipped sprite as realism/style references.

## Sprite preparation
- `build_sprites.py` uses the full-resolution `corrected_frames_v2/` overrides first (then the compact transparent frame PNGs checked into the handoff folder), and slices the four source atlases for all other frames. It writes transparent PNG source crops plus runtime WebP.
- The atlas cell positions and source crop extents are recorded in `assets/takasugi/sprite_manifest_v1.json`.
- Runtime images are WebP quality 89. The render sizes and offsets in `takasugi_calibration_v1.json` are the measured game-space values supplied through the sprite calibrator; they are applied per pose in `index.html`. Static upper defense uses `guard_high_walk1` as requested. The latest sprite set is about 727 KB.
- The 26 game poses: neutral, walk 1/2, run 1/2, upper/middle/lower guard, six guard-walk frames, upper windup/attack, middle thrust, lower slash, jump slash, pistol, hit, launch, down, struggle, get-up, and two clash poses.

## Gameplay
- Added as a playable roster choice in Ver.0.0.121 and available in one- and two-player modes.
- In Choshu single-player, Takasugi faces Katsura; choosing Katsura in Choshu faces Takasugi. Existing health, movement, defense, attack, blade hitbox, clash, and round rules are shared.
- No Takasugi voice source was included with the current request, so the character uses game SFX rather than a fabricated dedicated voice recording.

## Source and runtime
- Atlases and official reference: `source_atlases/`, `source_inputs/`.
- Transparent source slices: character-sheet folder root.
- Runtime: `assets/takasugi/` (26 poses, alias guard_mid, manifest).
- Roster portrait: `assets/portraits/takasugi.webp` (512x512).

## Current visual corrections
- Added a drawn katana to the middle guard, walking 1/2, running 1, falling launch, pistol, jump cut and hit frames. Repaired the cropped heads in pistol, jump cut and hit. Extended the middle-thrust blade.
- Replaced both running frames with distinct transparent, sword-bearing poses and recorded their per-pose game-space sizes.
