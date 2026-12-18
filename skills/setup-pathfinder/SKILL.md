---
name: setup-pathfinder
description: "Configure this story project for the Pathfinder skills: set up its issue tracker (local Markdown or Google Docs), ticket label vocabulary, and story doc layout. Run once before first use of the other story skills."
disable-model-invocation: true
---

# Set up Pathfinder

Scaffold the per-project configuration that the story skills assume:

- **Issue tracker**: where the map and tickets live (local Markdown by default; Google Docs is also supported out of the box)
- **Ticket labels**: the strings used for the canonical ticket statuses, types and participation
- **Story docs**: where the Story Bible, glossary, beat sheet, screenplay and Creative Decision Records (CDRs) live, and the consumer rules for reading them

This is a prompt-driven skill, not a deterministic script. Explore, present what you found, confirm with the writer, then write.

Writers are not engineers. Use everyday language, give one tip at a time, and never ask them to use a terminal or learn a file format. Open with one sentence: "We'll choose where your story lives and check what you already have before saving anything." If access fails, name the document or folder, say which access is missing and suggest the smallest next step.

## Process

### 1. Explore

Find the project root from the writer's request or the current project; if unclear, ask for the project folder or Drive link. Stay inside that scope. Use the host's available file or document tools; never assume access to a particular provider. Read whatever exists; don't assume:

- **Workspace**: a local folder (Git optional; note `git config user.name`) or a Google Drive folder (check metadata, read access, and edit or create permission where exposed). Don't create test documents, change sharing or invite collaborators.
- `CLAUDE.md` and `AGENTS.md` at the root (local only): does either exist? Is either a symlink? Is there already an `## Agent skills` section?
- `docs/agents/` or the Drive **Pathfinder Configuration** doc: does this skill's prior output already exist?
- `PATHFINDER.md` or an inline-rules configuration: output of an earlier version of this skill. Carry its values and custom instructions into the new files.
- `MAP.md` and `tickets/`, or a Drive Map doc and Tickets folder: a sign that a tracker is already in use. Note any older ticket types or status names.
- Story docs: `STORY-BIBLE.md`, `GLOSSARY.md`, `BEAT-SHEET.md`, `SCREENPLAY.md`, `screenplays/`, `docs/cdr/`, `docs/research/`, `docs/reviews/`, or their Drive equivalents. Read enough to tell current material from templates and older drafts.
- Shared-world signals: a `GLOSSARY-MAP.md` or `UNIVERSE-BIBLE.md` at the root, or a populated `stories/*/` with its own Story Bible. Their absence means a standalone story, which is almost every project. A series about one ongoing journey is still standalone.

### 2. Present findings and ask

Summarise what's present, what's missing and what you couldn't inspect. Then take the sections in order. One section, one answer, then the next.

Lead each section with the recommended answer so the writer can accept it with "yes". Give a one-line explainer only when the choice genuinely branches; skip a section entirely when exploration already settled it.

**Section A: Issue tracker.**

> Explainer: The "issue tracker" is where your story map and its decision tickets live. Skills like `pathfinder`, `to-tickets` and `pre-production` read from and write to it. Google Docs lets several writers work together; a local folder keeps the project on your computer.

Default posture: reuse the tracker already in use. For a fresh project, propose **local Markdown** unless the writer wants to collaborate. Offer:

- **Local Markdown**: the map and tickets live as files in this folder (`MAP.md`, `tickets/`)
- **Google Docs**: the map and tickets live as native Google Docs in a shared Drive folder
- **Other** (Notion, a spreadsheet, etc.): ask the writer to describe the workflow in one paragraph; record it as freeform prose

Keep one authoritative workspace. Switching providers on an existing project needs a separate migration plan and the writer's approval before anything moves.

Record the choice in the issue tracker doc. Resolve the active writer's name using the identity rule in the chosen template; ask for a distinct preferred name only when it's unknown, shared or ambiguous.

**Section B: Ticket label vocabulary.** Ask exactly one question:

> Do you want to keep the default ticket labels? (recommended: **yes**)

The defaults are the canonical statuses (`open`, `blocked`, `in-progress`, `resolved`, `out-of-scope`), types (`pathfinder:map`, `pathfinder:research`, `pathfinder:prototype`, `pathfinder:grilling`, `pathfinder:task`) and participation values (`Writer needed`, `Agent can proceed`), each label string equal to its name. On **yes**, write them as-is. Only if the writer says no, usually because existing tickets already use other names, collect the overrides so the skills reuse existing labels instead of creating duplicates. Skip the question when exploration found no tracker and a fresh project.

**Section C: Story docs.** Default to **standalone** (one Story Bible, `GLOSSARY.md` and `docs/cdr/` at the root). This fits almost every project; write it without asking.

Offer **shared world** (a root `GLOSSARY-MAP.md` and Universe Bible, with one folder per story under `stories/`) only when exploration found shared-world signals or the writer mentions several stories in one world. Then confirm the layout and which story to work on.

Preserve existing locations and document names. Confirming where a document lives does not approve its creative contents. Note competing drafts and any approval evidence for Pathfinder to weigh during charting.

### 3. Confirm and edit

Show the writer a draft of:

- The entry point: for local, the `## Agent skills` block to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4); for Google Docs, the **Pathfinder Configuration** doc
- The contents of the issue tracker, ticket labels and story docs files, with exact existing paths or links and planned locations

On a rerun, show only the changes, with enough context to review. If everything is already configured and unchanged, say so and write nothing. Let them edit before writing.

### 4. Write

Reread each target just before writing and preserve concurrent edits and unrelated content.

**Local: pick the file to edit:**

- If `CLAUDE.md` exists, edit it.
- Else if `AGENTS.md` exists, edit it.
- If neither exists, ask the writer which one to create; don't pick for them.

Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa); always edit the one that's already there. If both exist and the other already holds the Pathfinder block, keep it there. If the file is a symlink, keep the link and edit its target, unless the target is broken or outside the project; flag that first.

If an `## Agent skills` block already exists, update its Pathfinder subsections in place rather than appending a duplicate. Don't overwrite other skills' subsections or user edits to surrounding sections.

The block, with paths relative to the instructions file:

```markdown
## Agent skills

### Issue tracker

[one-line summary of where the map and tickets live]. See `docs/agents/issue-tracker.md`.

### Ticket labels

[one-line summary of the label vocabulary]. See `docs/agents/ticket-labels.md`.

### Story docs

[one-line summary of layout: "standalone" or "shared world"]. See `docs/agents/story-docs.md`.
```

If `docs/agents/issue-tracker.md` already exists for a different tracker (another skill set's), ask before replacing it. If an earlier `PATHFINDER.md` exists, move its values into these files and, once confirmed, reduce it to a pointer to the block; don't delete it.

**Google Docs: the entry point** is a native **Pathfinder Configuration** doc in the project folder. Never create local instruction files for a Google Docs workspace. Begin it with a short "Start here" for the writer: the project link and two example requests using the story's title ("Help me plan my story." for a new project, "Show me where we left off." for existing work) plus "What did you save and where?". Then three sections mirroring the block above (Issue tracker, Ticket labels, Story docs), each a one-line summary linking a native Doc of the same name in the project folder. Link by verified Drive URL; never identify a document by title alone when duplicates exist.

Then write the docs files using the seed templates in this skill folder as a starting point, filled with confirmed names, paths and links:

- [issue-tracker-local.md](./issue-tracker-local.md): local Markdown issue tracker
- [issue-tracker-google-docs.md](./issue-tracker-google-docs.md): Google Docs issue tracker
- [ticket-labels.md](./ticket-labels.md): label mapping
- [story-docs.md](./story-docs.md): story doc consumer rules + layout

For "other" trackers, write the issue tracker doc from scratch using the writer's description. Keep this skill folder's own paths out of project documents, so the rules read on their own. Don't create empty creative documents or folders; the story skills create them when needed.

Verify: reopen the entry point, follow every link to the files you wrote and to existing material, and check that no duplicate heading or guide was created. Tell planned locations apart from missing or inaccessible ones. If a write fails, report what was saved and what is still pending; never claim an unverified setup succeeded or silently switch providers.

### 5. Done

Tell the writer setup is complete, give the entry point's path or link, and name the story skills that will now read from these files (`pathfinder`, `to-tickets`, `pre-production`, `story-modeling`). Mention they can edit these files directly later; rerunning this skill is only needed to switch trackers or start over.

Creative decisions stay outside setup: during charting, `pathfinder` assesses creative progress, proposes the map and its earliest open question, and asks the writer to confirm.
