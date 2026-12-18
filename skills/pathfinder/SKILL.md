---
name: pathfinder
description: Chart a story development map from a new idea or existing work, or resume a named map or ticket. Coordinate decisions through writer approval of a reviewed beat sheet.
disable-model-invocation: true
---

# Pathfinder

Help the writer plan an animated story. Finish with a reviewed, writer-approved beat sheet grounded in the Story Bible. Screenplay drafting, screenplay tickets and production belong to a separate workflow.

## Help writers as they work

Use the writer’s language. Introduce a map as the story plan and a ticket as one question or task. When work is blocked, name the decision that has to come first and suggest a useful next step. Keep tracker mechanics in the background.

When asked for help, briefly explain the current step using an example from the story. Offer a sentence the writer can use next. A request for help never counts as approval or a change to the story. At a pause or handoff, say what was saved, where to find it and how to resume. Skip repeated explanations once the writer is comfortable.

## Start each session

Read the project configuration and its story document rules. If no configuration exists, follow [setup-pathfinder](../setup-pathfinder/SKILL.md) before publishing anything. Work in the selected story workspace. Resolve the current writer separately from the project creator. Respect existing names and locations.

Use the [map format](MAP-FORMAT.md), [shared ticket rules](../setup-pathfinder/ticket-rules.md) and the selected tracker instructions for [local Markdown](../setup-pathfinder/issue-tracker-local.md) or [Google Docs](../setup-pathfinder/issue-tracker-google-docs.md). Follow the linked instructions directly when the host lacks a skill loader. Verify access before edits. Report any unsaved work accurately.

Before asking the first story question, read Current project state on the map and the active ticket’s latest handoff. Establish what has been produced or published, what is approved for writing, and what decision is actually open. For an older map, recover this from linked episode records and recent decisions. Accept the writer’s explicit release confirmation as evidence of publication. Ask for the cut only when the task requires checking its contents. For a published episode being mapped retrospectively, ask about the unresolved interpretation or discrepancy; treat the recorded events and cut as established unless the writer requests a change.

Choose one mode. Chart a new idea or an existing story without a map. Work through an existing map unless the writer requests replanning. Ask which story or map only when the target is unclear.

Use [grilling](../grilling/SKILL.md) for one question at a time with a reasoned recommendation. Wait for the writer. Check established material before asking. Use [story-modeling](../story-modeling/SKILL.md) to flag conflicts and maintain confirmed knowledge. These paired instructions are also available through [grill-with-story-bible](../grill-with-story-bible/SKILL.md).

## Chart the Map

1. Agree on the story, scope, format and known constraints. Name the destination in one or two sentences. For a clear, single-session task, ask whether the writer wants a map before creating one.
2. Survey the planning stages below breadth-first. Identify established commitments and unanswered questions. For existing projects, cite evidence for completed, partial and unresolved stages. Preserve later drafts even when earlier decisions are incomplete. Check required reviews as described below.

   For existing work, apply the [creative decision history rules](../setup-pathfinder/story-docs.md#trace-creative-decisions). Show current, superseded and unresolved choices with source references. Link superseded choices to their replacements. Ask the writer to clarify ambiguous evidence before treating a disputed version as canon. If a new creative decision is needed, leave it for a ticket. Keep confirmed history out of the active queue.
3. Propose a map. Turn precisely stated questions into tickets, including blocked ones. Leave uncertain work under *Not yet specified*. List actual prerequisites and the first available ticket. For a new story, start with *Establish the Story Foundation*. Avoid guessing the cast, episode count or scene list.
4. Ask the writer to confirm or correct the proposed map and starting point. On approval, reuse existing records, create missing tickets, then link dependencies using real references. Check for cycles and missing links. Save and verify the map.
5. Identify independent research. When supported, start eligible research in separate contexts using the research instructions. Otherwise leave it available for direct investigation. Record any completed research as evidence only.
6. Return the map link and next ticket. End charting without resolving creative tickets.

### Check review evidence

For new, imported and resumed projects, check the linked report before advancing beyond each required review. A finished draft tells you what exists. Only a report tied to that version shows what was examined. Preserve earlier approvals and drafts. If evidence is missing or stale, propose or reuse the earliest required review ticket. Never reconstruct findings after the fact. During charting, list the gap, then finish map approval, verification and handoff. Run the review in its own session.

## Work Through the Map

Resolve at most one ticket per session, except for research. Each creative outcome can change the next ticket’s scope or dependencies. Save follow-ups for a fresh session.

1. Read the map first. Check the active tickets for the current writer’s `in-progress` claims before selecting new work. Follow the shared ticket rules for resumption. Summarize the latest progress and outstanding question. Offer to resume, release or switch and wait for the writer’s choice unless they already specified one. If no owned ticket or explicit choice applies, use the first eligible open ticket in map order. Check dependencies. If a named ticket is blocked, identify its prerequisites. If another writer owns it, preserve their claim. Do not silently substitute a different ticket.
2. Verify the current writer’s claim before work. Resume their existing claim from its latest handoff. For a new claim, verify open status, completed prerequisites and no assignee, then save and verify the owner, timestamp and in-progress status. If nothing is available, explain the actual blocker or check the completion conditions.
3. Read only the supporting context needed for this ticket. Follow its type below. Record confirmed creative decisions as they emerge. Capture unrelated questions for future work. If interrupted, preserve progress using the pause, release or transfer rules.
4. For a **Writer needed** ticket, confirm the decision or deliverable with the writer. For **Agent can proceed**, verify the stated deliverable and evidence. Leave any new creative choice open. Check the latest ownership and affected documents before writing. Record reasoning and links in the ticket, verify the changes, then mark it resolved. Leave incomplete work open or in progress as appropriate.
5. Update the map with a linked summary. Recheck affected dependencies, promote newly precise questions, flag invalidated decisions and move excluded work to *Out of scope* with reasons. Preserve other writers’ edits. Reopen the saved records to verify them.
6. Report the outcome, artifacts and next eligible ticket or blocker. Stop for this session.

## Ticket routing and planning order

Use the next unresolved prerequisite. Existing approved work can satisfy a stage. Size each ticket around one outcome a writer or agent can review in one session. Split larger work at a natural decision boundary. Use the participation labels below when creating tickets.

- **foundation** (Writer needed) — Use the paired interview and story-modeling instructions for all seven [foundation questions](../story-modeling/STORY-BIBLE-FORMAT.md) in one conversation when they fit. If they need separate sessions, split them into linked groups. If interrupted, pause the current ticket with the confirmed answers and first unanswered question. Confirm the whole foundation before developing profiles.
- **character** (Writer needed) — Use the same pair for one principal or supporting character per ticket. Group minor characters. Cover physiology, sociology and psychology, with dramatic function recorded separately.
- **structure** (Writer needed) — Follow [seven-point-story-structure](../seven-point-story-structure/SKILL.md) with the paired interview. Work one beat per ticket in plotting order. Record the beats in narrative order. Apply the arc across a serial as a whole.
- **beat-sheet** (Writer needed) — Build the sheet in narrative order around the seven confirmed structural anchors. Between them, record the smaller actions, choices, discoveries and consequences that make each turn believable. Give each entry a stable reference, its structural anchor, the change and its intended audience effect. Keep the episode count and cuts open except for existing writer commitments. Work on one connected stretch per ticket when needed.
- **review** (Writer needed) — Create or reuse *Review the Beat Sheet*. Run [review](../review/SKILL.md) on the complete saved sheet. For Craft, trace the seven structural functions, transitions, causes and payoffs. For Creative Intent, check motivation, dramatic meaning, world rules and the intended audience experience against the Bible and confirmed decisions. Link the report, record the writer’s responses, group accepted fixes into revision tickets and recheck affected material.
- **decision** (Writer needed) — Use the paired interview for other creative questions.
- **rough-draft** (Writer needed) — Prepare a disposable sample scene, tone paragraph or beat told two ways to explore one question about how the story should feel. Link it as exploratory evidence. Invite the writer’s reaction and record only the preference they confirm. Keep the sample outside canon and the screenplay.
- **research** (Agent can proceed) — Follow [research](../research/SKILL.md). Link findings and return story implications separately. The writer decides what becomes canon.
- **revision** (Writer needed) — Reuse the originating skills. Link the relevant finding, update approved material and flag affected work. Return the revised material for review for Craft and Creative Intent in a later review session.
- **screenplay** (Writer needed) — Reserved for the downstream writing workflow. Preserve any existing draft or ticket. Exclude it from the planning queue.

## Finish planning

After the last outline unit, create or reuse *Review the Scene Outline* as a separate review ticket. End the unit session. On the review ticket, use the complete-plan step in scene-outlining. Verify current reports for both the narrative structure and complete outline before joint approval. If unresolved work affects the plan, identify the necessary ticket and stop. If the plan is ready, present both documents together for explicit approval. Unit approvals alone are insufficient. This is a completion check, not a second creative ticket.

Record the writer’s approval and the two approved document references on the map. Verify the saved state and hand off the links. Stop without drafting the screenplay.
