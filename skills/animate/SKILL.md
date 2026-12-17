---
name: animate
description: Turn a Pathfinder production handoff or approved shot into a quoted 480p Higgsfield animation draft using Happy Wan or Seedance 2.5. Use for draft footage, review and retakes.
---

# Animate

## Retrieve the shot
Read the active Pathfinder configuration, approved pre-production package, screenplay excerpt, shot plan and latest handoff. Follow the project's ticket and version rules. Work on the requested shot or one ready shot at a time. Resolve an ambiguous target with the filmmaker. For a standalone shot accept equivalent approved inputs. Never generate to fill missing references.

Retrieve exact approved character and location images, performances, voice IDs, props and applicable previz from the configured Drive and Higgsfield libraries. Match the current scene and verify access. Resolve existing jobs before uploading. For private inputs obtain authorization before external transfer. Return missing requirements to pre-production. Respect intentional omissions. Keep rejected takes out of references.

## Choose a draft
Check live models_get parameters, media compatibility and supported durations. Honour the requested model. Otherwise compare valid options with estimate_video_cost and recommend the cheaper compatible one, explaining tradeoffs. Never substitute silently.

For both models, aim for 15 seconds or less when timing is flexible because the filmmaker has observed quality issues on longer shots. Honour planned durations through 30 seconds without automatically splitting or shortening them. For longer material propose cuts at natural beats with matching exit and entry poses. Get approval before splitting. Never truncate dialogue.

- Happy Wan (happy_wan) uses mode generate, resolution 480p, whole seconds 4–30 inclusive within current limits.
- Seedance 2.5 (seedance_2_5) uses resolution 480p, draft true, omni_reference with media or t2v for approved prompt-only work. Use whole seconds 4–30 within current limits. Omit draft_job_id entirely. Never finalize, upscale or extend automatically.

Preserve the approved aspect ratio and timing. If unsupported, stop and offer options. Use verified direct media when Elements are unsupported. Map image_references, video_references and audio_references to their actual order. Check total reference length. Use exact first or last frames only if required and compatible.

## Compose and quote
Write one prompt per clip. State duration, framing, lens, camera path, lighting, style and continuity. Map each visible character to the correct reference. Use character cards for appearance and voice only, ignoring studio backgrounds and turnaround motion. Treat previz as blocking and timing only. Remove all proxy geometry and orientation colours. Describe action, pauses, eyelines and contact by timestamp. Bind each voice to one speaker, use approved dialogue verbatim and keep silent characters silent. Specify the ending pose and cut.

Always include “No background music, score, soundtrack, musical transitions or accompaniment. Include only specified dialogue, natural ambience and sound effects. Preserve indicated silence.” Disable generated audio for fully silent shots where supported.

Show the prompt, reference order, model, resolution, duration, take count and live credit estimate for the exact parameters. Default to one take. Wait for explicit approval covering this quote before generate_video. Never spend when cost is unknown. Requote changes and retakes. A prompt-only request ends before submission.

## Review and hand off
Record the job ID immediately. Check status before any retry. Retrieve the exact completed job and verify resolution, duration and draft state. Inspect playback against the approved plan and previz, checking identity, geometry, motion, timing, voice, lip sync, extra speech and music. Identify unverified checks. Report timestamped issues and propose one focused correction at a time.

Save the take in the configured production workspace under the current scene and shot, with a new version, prompt, source links, job ID, parameters and actual cost when available. Verify saved links and report any unsaved work. Return the preview for filmmaker review. Preserve alternatives. Record accepted drafts separately from final footage and leave music to post-production.
