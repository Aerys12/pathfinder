---
name: to-tickets
description: Break a plan, spec, or conversation into tracer-bullet tickets, each declaring its blockers, and publish the approved breakdown to the configured tracker.
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into **tracer-bullet tickets**. Each ticket delivers one independently reviewable result and names the tickets that must finish before it can start.

Use the project's configured tracker and triage vocabulary. If either is missing, ask the writer to run `setup-pathfinder`.

## Process

### 1. Gather context

Work from the conversation. If the writer supplies a reference, such as a plan, document, or issue, read its full body and comments.

### 2. Explore the story project (optional)

If the current state is unfamiliar, inspect relevant outlines, drafts, released work, and existing tickets. Use the Story Bible’s vocabulary and respect applicable Creative Decision Records. Look for small changes that would make the work easier.

### 3. Draft vertical slices

- Give each ticket a narrow, complete outcome. For example, one playable scene includes its action and dialogue together.
- Make each result demonstrable or verifiable on its own.
- Size each ticket to fit in one fresh context window.
- Put any enabling changes first.

For each ticket, list only the tickets that genuinely **block** it. A ticket with no blockers can start immediately.

**Wide mechanical changes are the exception.** When changing a shared convention would break references across the project, use **expand–contract**. First introduce the new form alongside the old one. Then migrate references in independently verifiable batches, each blocked by the expansion. Finally retire the old form in a ticket blocked by every migration batch. If batches can only be verified together, keep them in a shared working version and have them all block a final integration and verification ticket.

### 4. Quiz the writer

Present a numbered breakdown. For each ticket, show its **Title**, **Blocked by**, and **What it delivers**.

Ask whether the granularity feels right, whether each blocker is a genuine prerequisite, and whether any tickets should be merged or split. Revise until the writer approves the breakdown.

### 5. Publish the tickets to the configured tracker

Publish in dependency order, blockers first. Reuse matching tickets when resuming an interrupted publication.

- **Local Markdown:** Write one file per ticket in the configured ticket folder. Use the next available number and a descriptive slug. List blockers by number and title, with relative links.
- **Google Docs:** Create one document per ticket in the configured Tickets folder, using the next available number and a descriptive title. Link each blocker by title to its actual document.
- **GitHub or GitLab:** Create one issue per ticket. Use native blocking relationships where available and fall back to a “Blocked by” section with real issue references. If the source was an issue, make each ticket its sub-issue. Apply the configured participation label (`Writer needed` or `Agent can proceed`).
- **Other issue tracker:** Follow the configured tracker description.

Leave the parent issue’s content and status unchanged. Work the **frontier**: any ticket whose blockers are all complete.

### File or document template

```markdown
# <NN>: <Ticket title>

**What to build:** <The complete result the writer can review.>
**Blocked by:** <Linked ticket numbers and titles, or “None (can start immediately)”.>
**Status:** <Configured status, such as open or blocked.>

- [ ] <Observable acceptance criterion>
- [ ] <Observable acceptance criterion>
```

Retain any additional fields required by the configured tracker.

### Issue template

```markdown
## Parent (optional)

<Parent title and tracker reference>

## What to build

<The complete result the writer can review.>

## Acceptance criteria

- [ ] <Observable acceptance criterion>
- [ ] <Observable acceptance criterion>

## Blocked by

<Blocking issue references, or “None (can start immediately)”. Omit when using native blocking relationships.>
```

Avoid brittle file paths and implementation snippets in either form. If a prototype captures a decision more precisely than prose, include only the relevant excerpt and identify its source.
