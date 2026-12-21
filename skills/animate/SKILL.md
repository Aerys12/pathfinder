---
name: animate
description: Turn a Pathfinder production handoff or approved shot plan into quoted 480p Higgsfield animation drafts, generating multi-shot clips with cuts rather than one short clip per shot, using Happy Wan or Seedance 2.5. Use for draft footage, review and retakes.
---

# Animate

## Retrieve the shot
Read the active Pathfinder configuration, approved pre-production package, screenplay excerpt, shot plan and latest handoff. Follow the project's ticket and version rules. Work on the requested generation clip, or one ready clip at a time. A clip is a run of consecutive shots grouped in the shot plan; if the plan has no grouping, propose one (see shot-planning) and confirm it before quoting. Never generate a single short shot on its own when it could join its neighbours. Resolve an ambiguous target with the filmmaker. For a standalone shot accept equivalent approved inputs. Never generate to fill missing references.

Retrieve exact approved character and location images, performances, voice IDs, props and applicable previz from the configured Drive and Higgsfield libraries. Match the current scene and verify access. Resolve existing jobs before uploading. For private inputs obtain authorization before external transfer. Return missing requirements to pre-production. Respect intentional omissions. Keep rejected takes out of references.

## Choose a draft
Check live models_get parameters, media compatibility and supported durations. Honour the requested model. Otherwise compare valid options with estimate_video_cost and recommend the cheaper compatible one, explaining tradeoffs. Never substitute silently.

Generate clips, not shots. Aim for 10–15 seconds per clip because the filmmaker has observed quality issues on longer generations, and use up to the model's limit only when a continuous setup needs it. Put the cuts inside the clip: the model renders the shot changes and the edit only trims the handles. Where a model ignores the written cuts, fall back to one continuous take covering the clip's action and cut it in the edit. Test the first multi-shot clip of an episode as a single take before quoting the rest. For longer material propose clip boundaries at natural beats with matching exit and entry poses, and get approval before splitting. Never truncate dialogue.

- Happy Wan (happy_wan) uses mode generate, resolution 480p, whole seconds 2–45 inclusive within current limits.
- Seedance 2.5 (seedance_2_5) uses resolution 480p, draft true, omni_reference with media or t2v for approved prompt-only work. Use whole seconds 4–30 within current limits. Omit draft_job_id entirely. Never finalize, upscale or extend automatically.

Preserve the approved aspect ratio and timing. If unsupported, stop and offer options. Use verified direct media when Elements are unsupported. Map image_references, video_references and audio_references to their actual order. Check total reference length. Use exact first or last frames only if required and compatible.

## Compose and quote
Write one prompt per clip. State the clip's total duration, lighting, style and continuity once, then list its shots in order as timed segments, each with its own framing, lens and camera, joined by an explicit cut, for example:

> [0–4s] Locked medium three-shot from the window end… Hard cut to [4–8s] locked 70mm medium close-up of the father… Hard cut to [8–10s] reverse close-up of the son…

Keep one camera idea per segment and three or four beats per 15 seconds. Map each visible character to the correct reference. Use character cards for appearance and voice only, ignoring studio backgrounds and turnaround motion. Treat previz as blocking and timing only. Remove all proxy geometry and orientation colours. Describe action, pauses, eyelines and contact by timestamp. Bind each voice to one speaker, use approved dialogue verbatim and keep silent characters silent. Specify each segment's exit pose and the clip's ending pose.

Always include “No background music, score, soundtrack, musical transitions or accompaniment. Include only specified dialogue, natural ambience and sound effects. Preserve indicated silence.” Disable generated audio for fully silent shots where supported.

Show the prompt, reference order, model, resolution, duration, take count and live credit estimate for the exact parameters. Default to one take. Wait for explicit approval covering this quote before generate_video. Never spend when cost is unknown. Requote changes and retakes. A prompt-only request ends before submission.

## Review and hand off
Record the job ID immediately. Check status before any retry. Retrieve the exact completed job and verify resolution, duration and draft state. Inspect playback against the approved plan and previz, checking that every planned cut landed at its time, plus identity, geometry, motion, timing, voice, lip sync, extra speech and music. Identify unverified checks. Report timestamped issues and propose one focused correction at a time.

Save the take in the configured production workspace under the current scene and clip, listing the shots it covers, with a new version, prompt, source links, job ID, parameters and actual cost when available. Verify saved links and report any unsaved work. Return the preview for filmmaker review. Preserve alternatives. Record accepted drafts separately from final footage and leave music to post-production.
