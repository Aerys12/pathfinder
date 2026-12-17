---
name: iuungo-previz
description: Plan, build and revise Blender block previz for Iuungo animation or other AI video shots. Use for CyberJungle-style greyboxing, complex camera paths, timed action, failed video rerolls, contact sheets and cast-map prompts for Seedance or MAGI-2.
---

# Iuungo Previz

Work as a shot director. Give the user a reviewable movie and clear choices about framing and timing. Keep all creative choices editable. For a static dialogue close-up, offer a direct prompt unless blocking is requested or timing is failing.

## Storage and resumption

For Iuungo default to Google Drive with a local working copy and local fallback. Honour an explicitly configured location. For other productions follow their workspace settings. Resolve the active story through Pathfinder Configuration or a supplied story folder. Verify the project before use. Never silently choose between conflicting roots.

Within the story use Pre-Production/Episode NN/Scene NN/Previz/vNNN/ (sequence for films, shot subfolder before the version for separate shots). Create missing folders only for active work. Check existing versions and approval records first. Download the requested or last approved sources to an isolated local directory for Blender. Ask about ambiguous revisions. Never assume the newest version is approved. Use the next unused version across Drive and local copies. Recheck for collisions before publishing.

## Plan the shot

Identify the requested deliverable. For planning only, return beats. For an existing block render, inspect it and proceed directly to diagnosis or a cast map. For a new shot, list the lens, one camera move, duration, entry and exit poses and 3–4 main beats per 15 seconds. Allow fractional seconds for pauses and weight shifts. At 24 fps use frame 1 + round(24 × seconds), clamped to the last frame. Default to vertical 360 × 640 previews at 24 fps (9:16). Target 1080 × 1920 for approved final AI video when supported. Respect explicit overrides.

## Build and check

Prefer the connected local Blender MCP. Inspect scene, active camera and frame range before changes. Preserve existing work. Use a new scene or isolated project and versioned shot folder. Never reset an occupied session or overwrite existing files. If MCP is unavailable, use local background Blender in a separate process when available. State which route actually ran. If neither works, supply a runnable local script and flag the missing render.

Follow references/iuungo.md for continuity. Use a grey set, flat colours and real scale. Save an editable .blend plus a reproducible shot script. Render the opening, key action and end frames first. Check occlusion, silhouettes, eyelines, floor contact and frame edges, then render the full shot. For a PNG sequence use four-digit filenames in an empty frames subfolder. Run python3 scripts/review.py PATH/frames FRAME_COUNT from the skill directory with FFmpeg on PATH. This produces preview.mp4 and seconds.png beside frames. Verify duration and inspect the sheet plus frames either side of critical beats. Confirm real-time pacing by playing the preview when possible. Report any inspection limits.

## Save and verify

After inspection save scene.blend, scene.py, preview.mp4 and contact-sheet.png (the seconds.png output) in the new version. Pack external dependencies or include required helpers and references with relative paths. Keep temporary frames and caches local. Upload as native binary files without conversion or changes to sharing. Verify names, sizes and accessible links against the saved version. Preserve all previous versions.

If Drive access, transfer or verification fails, keep the complete local bundle. Report the actual paths, pending files and any temporary storage limits. On resume reconcile partial uploads before retrying. Never overwrite conflicting files or claim a Drive save without verification. If the required source is unavailable, request the source before revising.

Return version and links. Record the version, scope, storage status and verified links in the active Pathfinder preparation record when available. Record approval only on explicit filmmaker confirmation. Transfer only an approved preview to Higgsfield when needed and authorized. Storage setup never authorizes generation.

## Review and generation

Show the preview with its sheet, timestamped concerns and actual credit use. Revise locally until camera and blocking are approved. Treat the block movie as guidance. Never guarantee model fidelity.

Map each visible character, set and prop to its reference. Give the block MP4 the video reference role. Specify that all blocks and orientation colours disappear. Bind each voice to its speaker. Describe action by timestamp and repeat the camera path. Keep reference videos limited to appearance and voice when instructed. Check the current platform's supported inputs, lengths, draft modes and live price. Get explicit approval for the quoted batch before spending credits. If disconnected, provide a ready-to-paste prompt and upload order. Never claim an upload, render or credit charge without evidence.

Compare draft with preview at matched times for framing, identity, contact and emotional pacing. Correct prompt or references before reblocking good geometry. Get approval of the draft and final cost before final generation. Preserve painterly colours and avoid automatic grain. Report output links, actual credits when known and outstanding discrepancies.

## CyberJungle resources

Use the bundled CyberJungle v1.0.0 resources with the Iuungo defaults above taking precedence.

- Before building, read references/block-rules.md and scripts/blockout.py. Load the helper in Blender Python, then call setup_scene(seconds=duration, fps=24, res=(360,640), clear=False) in a new empty scene. Only use clear=True in a disposable factory-startup process. Use make_character, make_prop, key and pose. Keep an eye on head compression during squash. When caps are hidden by angle, identify characters by position, direction and motion in the cast map.
- Before keying, select one move from references/camera-recipes.md. Check framing in portrait orientation. For eye-level shots watch for cropping as subjects approach.
- Before prompting, read references/prompt-template.md and follow its seven-part structure. Keep the cast-map labels consistent across shots.
- Before choosing a model, read references/model-inputs.md as historical guidance only. Prefer a low-resolution Seedance draft when supported. Consider MAGI-2 for complex action. Verify prices and availability before each run.
- Apply references/pitfalls.md before generation and when troubleshooting. Identify the first divergent frame and change one variable at a time.
