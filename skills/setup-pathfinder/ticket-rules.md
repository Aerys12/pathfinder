# Shared ticket rules

Apply these rules to every planning ticket. Use descriptive titles in conversation and links. Keep the map concise and open ticket details on demand.

## Screenplay work

For draft-screenplay, apply the same lifecycle, claims and handoffs to screenplay tickets and their reviews and revisions. In both tracker guides, skip planning map reads and updates for queue management. Find these tickets by their linked source in the configured ticket folder. Use screenplay story order for selection and record resolutions and links directly in the tickets. Check the planning handoff for approval.

## Pre-production work

Apply the screenplay lifecycle and tracker exceptions to preparation, readiness and revision tickets. Use the active preparation document for queue order, dependencies and resolution links. Check current scope before claiming work. Keep these assignments outside planning and screenplay queues.

## Ticket contents

Record the title, type, participation, question or task, status, linked dependencies, assignee, claim timestamp, discussion, handoffs, resolution and supporting links. Use timestamps with a time zone. Preserve earlier discussion and attribute decisions to the writer.

Use **Writer needed** when completion requires a creative choice, reaction or approval. The agent may prepare options. Record the writer’s answer in their own terms. If they have not answered, leave the choice open. Never answer for them. Use **Agent can proceed** for a self-contained, verifiable task such as evidence gathering. Participation is independent of the assignee. For older tickets without a label, apply the type’s default and save it on the next authorized ticket update.

## Operations

1. Create tickets for precise questions, then link dependencies using real targets. Keep uncertain future questions under *Not yet specified*. Flag cycles or missing dependencies for clarification.
2. Mark a ticket `blocked` while a prerequisite is outstanding. Make it `open` once all prerequisites are satisfied. When a prerequisite is excluded, reassess the dependency with the writer.
3. Check for unfinished work using the resumption rules below. Read the latest state. Claim only an open, unassigned ticket with satisfied dependencies. Set `in-progress`, owner and time together. Verify before working. Leave another writer’s claim intact. If verification fails, stop work on that ticket and resolve the conflict.
4. Resume only as the current owner after reading the latest handoff. Resolve one ticket per session except for research. Independent writers may work on separate eligible tickets.
5. Set `resolved` after confirmation of the decision or completion of the task and documentation updates. Link the resolution from the map with a brief summary. Recheck dependencies and capture newly surfaced questions.
6. Use `out-of-scope` for deliberately excluded work. Record the reason and link from the map’s *Out of scope* section. Keep it out of confirmed story decisions and future work on this map. Reopening the subject requires a new effort explicitly requested by the writer.

## Resuming a session

Check current ownership across this map’s tickets, even when there are no open tickets. For the current writer’s `in-progress` work, use the latest handoff or ticket discussion to summarize progress and identify the next unanswered question. If several tickets qualify, show their titles and ask which to resume. Never guess at missing progress.

Offer to resume before claiming new work. Wait for the writer unless an explicit request already selects a ticket or action. An explicit switch preserves existing claims and records a pause handoff if needed. Release only on the owner’s instruction. If the writer names a blocked or unavailable ticket, explain why and leave existing claims intact.

When no owned ticket or explicit choice applies, select the first eligible open ticket in tracker order. Recheck ownership and dependencies immediately before continuing. If no ticket is eligible, report remaining blockers. Never infer that the project is complete from an empty open queue.

## Handoffs

The owner records a dated note with confirmed decisions, outstanding questions, relevant links and recommended next steps. Preserve the previous history.

- **Pause** keeps the current assignment and `in-progress` status.
- **Release** clears the active assignment and returns the ticket to `open` or `blocked` according to prerequisites.
- **Transfer** requires the current owner’s explicit instruction. Record the recipient and time, retaining `in-progress`.

Verify the saved assignment. Claims never expire simply because time has passed.

## Session close

End each ticket or planning session with one handoff from the outer coordinator. Include charting, pauses, blocked sessions and final approval. When the writer confirms a durable project fact such as an episode’s publication, save it with attribution in the relevant record and refresh the Notes (or existing Current project state) on the story map during the same authorized update. Carry the established milestone and the remaining question into the fresh-chat prompt when relevant. First verify the saved map or stage tracker, ticket and relevant outputs. For unfinished work, preserve confirmed decisions, the unresolved question and next action when authorized.

1. **Done** — State what changed and link saved results by title. Say “You can start a fresh chat now” only when the records needed to resume are verified. Disclose unsaved work and include its essential context in the prompt if needed.
2. **Next** — Recommend one eligible ticket or the precise approval, question or blocker. Prefer the writer’s unfinished work. Do not claim or start new work.
3. **Paste into a new chat** — End with one self-contained prompt in a plain-text code block. Include the project, story, stage, real configuration or map URL or absolute local path, ticket name and link when available, and first action. Ask the new session to recheck saved state, ownership and dependencies. Avoid placeholders and unsupported commands.

After charting suggest the agreed starting ticket. If approval is pending, request review first. Resume paused work from the same ticket. If blocked, offer the recovery step. If complete, identify the approved handoff and offer to inspect it. Never infer approval to advance stages, generate media or spend credits.
