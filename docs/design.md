# Pathfinder design notes

15 December 2026 · Working draft

## Agreed purpose

Pathfinder guides a writer from an idea to a single approved beat sheet, using the Story Bible to record established knowledge. Planning ends with approval of the reviewed beat sheet. A separate implementation workflow handles screenplay drafting, review and revisions through approval for pre-production.

The writer makes creative decisions. Pathfinder helps uncover those decisions and preserves enough context for another LLM to continue the work. The workflow should work from plain text without relying on a particular provider’s memory, tools or agent system.

## Project scope

Default to one story with a root-level `STORY-BIBLE.md`. A series following one overarching narrative can use this structure across episodes. Introduce `UNIVERSE-BIBLE.md` only when multiple stories need shared creative knowledge. Infer the scope from existing project files and the writer’s stated intent.

Keep skills, templates and instructions independent of any particular production. Iuungo is the first application of Pathfinder.

## What each project needs

| Record | What it holds |
| --- | --- |
| Map | The destination, project notes, links to resolved decisions, questions still taking shape and scope boundaries. |
| Decision tickets | One clearly stated question per ticket, its dependencies and the reasoning behind its resolution. |
| Story Bible | The current, agreed understanding of the story. |
| Beat sheet (BEAT-SHEET.md) | The seven structural landmarks paired with the story events that fulfill them. |
| Screenplay | The downstream writing workflow produces this document for pre-production. |

## Two modes adapted from Wayfinder

Pathfinder has exactly two operating modes. Use *Chart the Map* for a new idea or an existing story that needs a development map. Use *Work Through the Map* to resume an existing map, with an optional named ticket.

Use the filmmaking stages to identify prerequisites and anticipate later work. For example, a new story can start with *Establish the Story Foundation* while the supporting cast is still unknown. Keep character development under *Not yet specified* until individual tickets can be clearly defined.

### Chart the map

Agree on the story to plan and the scope of the Story Bible and Beat Sheet. Explore the story broadly enough to identify open questions. If the work fits in one session and the path is clear, ask whether a map would help.

Create tickets for questions precise enough to ask, even when another decision blocks them. Link dependencies after the tickets exist. Keep less defined areas under “Not yet specified.” Identify research that can proceed independently. End charting without resolving creative tickets.

### Work through the map

Read the map. Use a ticket the writer names; otherwise resume the writer’s unfinished claimed ticket from its latest note, or select the first eligible open ticket in tracker order. Progress lives in tickets, not the map’s Notes, and there is no end-of-session ritual: the next session finds its place from the tickets. To carry a conversation into a fresh chat or another assistant, the writer can run the optional [handoff](../skills/handoff/SKILL.md) skill. Verify the claim using the configured tracker. Load only relevant context and invoke the supporting skills needed for that ticket. Work through the question with the writer, checking for conflicts with established story facts. Update the Story Bible as agreements emerge.

Record the resolution in the ticket and link it from the map. Revisit affected decisions and dependencies. Turn newly clear questions into tickets and move excluded work out of scope.

**Resolve at most one ticket per session, except for research tickets.**

### From decisions to writing tasks

Pathfinder manages discovery. When approved material is ready for a work breakdown, delegate to [to-tickets](../skills/to-tickets/SKILL.md). The skill proposes independently reviewable deliverables, acceptance criteria and genuine dependencies. After writer approval it publishes the tickets in the configured workspace and returns links for Pathfinder to index. It leaves the parent ticket unchanged.

Build tickets for missing beat-sheet material and its review. Episode drafting belongs to the writing workflow.

### Ticket types and supporting skills

Use the four Wayfinder decision-ticket types, with corresponding story-specific skills:

| Type | Supporting skills |
| --- | --- |
| `research` (AFK) | `research` |
| `prototype` (HITL) | `screenwriting` for an exploratory sample |
| `grilling` (HITL) | `grilling` and `story-modeling`, plus the relevant specialist from the map's Notes |
| `task` (HITL or AFK) | Work needed to unblock a decision |

Keep screenplay and production assignments outside the planning map. Preserve existing ticket identities and history.

## Agreed Story Bible sections

See the [Story Bible format](../skills/story-modeling/STORY-BIBLE-FORMAT.md) for file locations, section conventions and guidance on shared story worlds.

Create the Story Bible when the writer settles the first creative decision. Add each section only when it has something to record, and update it as further decisions are confirmed. Omit empty headings and placeholders.

1. **Story Foundation** captures the protagonist’s journey in seven short answers.
2. **Story overview** covers premise, genre, format, audience and tone.
3. **Themes** capture the central questions and intended meaning.
4. **Characters** covers motivations, fears, relationships and arcs.
5. **Narrative structure** uses the Seven-Point Story Structure exclusively.
6. **World-building and recurring motifs** covers settings, world rules, symbolism and parallels.
7. **Narrative principles** preserve creative commitments that constrain future writing.

### Story Foundation

Begin story development with one decision ticket titled *Establish the Story Foundation*. Use `grilling` to work through all seven questions within that ticket. Ask one question at a time, follow up where needed and record each confirmed answer in the Story Bible. Aim for one or two sentences per answer.

1. What does the protagonist’s ordinary life look like, and what is their central flaw?
2. What inciting incident disrupts that life?
3. What do they want to achieve in response, and what is their plan?
4. What makes them realize what is really going on?
5. How do they make things worse, and how does that failure break them down?
6. How do they pick themselves back up and face the final challenge?
7. What does their life look like afterward?

Review all seven answers together with the writer. Close the ticket once the writer confirms the foundation as a whole, then develop character profiles. Develop the seven structural landmarks and the concrete events that fulfill them, then review the single beat sheet before drafting the screenplay. The foundation summarizes the story. A single answer may inform several beats. Revisit earlier answers when later discoveries call them into question.

### Narrative structure

Pathfinder supports only the [Seven-Point Story Structure](../skills/seven-point-story-structure/SKILL.md). The supporting skill guides beat development. Pathfinder adds a character lens to Wells’ method. Pinch Point 1 pressures the old identity and Pinch Point 2 tests the emerging identity. Once the Story Foundation and character profiles are established, create one decision ticket per beat. Work through the tickets in plotting order, one per session.

1. Resolution
2. Hook
3. Midpoint
4. Plot Turn 1
5. Plot Turn 2
6. Pinch Point 1
7. Pinch Point 2

For each beat, examine its dramatic function, emotional impact, causes and consequences, and how it connects to the other beats.

Record the landmark–event pairs in the beat sheet in narrative order and link it from the Story Bible.

1. Hook
2. Plot Turn 1
3. Pinch Point 1
4. Midpoint
5. Pinch Point 2
6. Plot Turn 2
7. Resolution

For serialized stories, apply the seven points to the overarching narrative. A beat can span several episodes, and an episode can contain multiple beats. Let the story determine the episode count. Individual episodes do not need their own complete seven-point arc.

### Planning and writing handoffs

Build the beat sheet from the seven structural landmarks and their corresponding story events. Review the complete sheet for structural integrity and Creative Intent. Record approval of its exact version before writing.

Draft Screenplay maintains a master index linking one editable script per episode. For a series, the writer approves an episode breakdown of the next stretch of story (each episode’s beats, turn, ending hook and estimated runtime, via scene-outlining) and extends it as the moments between beats emerge; episodes are drafted, reviewed and approved one at a time in order, each read with the approved episodes before it and checked to fit the runtime target (90 seconds unless the Story Bible sets another). Each approved episode goes to To Episodes for its production ticket, so episodes can release while later ones are written. A whole-screenplay review runs once the last episode is approved.

### Character profiles

After the writer confirms the Story Foundation, create one development ticket for each principal and supporting character. Give each a dedicated interview covering physiology, sociology, psychology and narrative function. Group minor characters in one ticket. Link dependencies when developing one character requires a decision about another.

Every complete character profile covers three required dimensions. Build the profile progressively as the writer establishes details. A partial profile can begin with any dimension. Leave unresolved details open without inventing facts or adding empty headings.

- **Physiology** covers physical characteristics, health, posture and movement.
- **Sociology** covers family dynamics, employment, education, living history, economic circumstances, culture and social relationships.
- **Psychology** covers temperament, beliefs, motivations, fears, strengths, flaws and internal contradictions.

Document the character’s dramatic function, story-specific wants and needs, and arc separately from the profile. This lets a recurring character take on different roles across stories while retaining an established background.

Match the depth of each entry to the character’s narrative importance.

| Role | Expected depth |
| --- | --- |
| Principal | Explore all three dimensions in depth. |
| Supporting | Cover the details relevant to the story across all three dimensions. |
| Minor | Give a brief description of relevant characteristics. |
| Background | Create a profile only if the character becomes narratively significant. |

### Example from the Healer series

The Story Bible records that one garden changes with each traveller. A meaningful choice demonstrating growth causes something to blossom. Iuungo leaves that connection unexplained. If a later draft introduces seven separate gardens, Pathfinder should flag the conflict and ask whether the writer intends to change the rule.

## Agreed interview cadence

Ask one question at a time, even when several questions are ready. Wait for the writer’s answer, then reassess which question to ask next. A creative choice can change the assumptions behind other questions that seemed independent.

Pair each creative question with a recommended answer and a brief reason grounded in established decisions, narrative principles and relevant research. Surface inconsistencies and leave room for the writer to choose a different direction.

## Agreed interview scope

When Pathfinder invokes grilling for a ticket, follow related questions only when their answers are necessary to resolve that ticket. Capture other discoveries as new tickets if the question is clear, or under “Not yet specified” if it still needs shaping. Leave those decisions for a later session.

## Agreed research handoff

`grilling` checks project documents first. When a question requires external evidence, it passes the question to `research`. A host that supports background agents can delegate the work in a fresh context. Otherwise, the assistant follows the same research instructions directly.

`research` records findings in a Markdown note, cites the source for each claim and flags anything it cannot verify. Research informs the writer’s choices. Only the writer can decide what becomes story canon, and `story-modeling` records those decisions in the Story Bible.

## Agreed research storage

Stories in the same production universe share a research library. Check existing notes before starting a new investigation. Each story can reference the same findings while the writer decides separately how they apply to that story.

Maintain one document per research topic. When new evidence expands or contradicts earlier findings, update that document in place, cite the evidence and record the last updated date. If a conclusion changes, explain what changed and why. Use the workspace’s available version history.

When a creative question prompts research, return the potential implications for that decision to the writer or calling skill. Explain which findings support the interpretation and where uncertainty remains. Keep story-specific observations out of the shared research document. The writer decides whether to change the story.

## Review skill scope

One `review` skill adapts its criteria to the material under review. Writers can invoke it independently at any stage. Pathfinder calls review for the complete beat sheet. Draft-screenplay calls it for every assignment and again for the assembled screenplay. Each caller presents both passes, records writer decisions, verifies a linked report for the version under review and checks accepted revisions before advancing. Apply the same evidence rules to imported and resumed projects. Surface missing reviews without discarding prior work. The other review types are available on request.

| Material | Focus |
| --- | --- |
| Story Foundation | Premise, transformation and dramatic potential |
| Character profile | Psychological coherence, motivations and contradictions |
| Narrative structure | Causality, escalation, stakes and structural integrity |
| Scene outline | Dramatic purpose, progression and pacing |
| Screenplay | Dialogue, subtext, visual storytelling and continuity, alongside the full final review criteria |

### Independent review passes

The [review skill](../skills/review/SKILL.md) runs Craft and Creative Intent in parallel with separate briefs and fresh contexts when supported. Other hosts use two sequential passes. Preserve both reports and summarize each separately without a combined score.

### Review history

Save each review in the project’s `docs/reviews/` directory as a sequentially numbered Markdown file, starting with `0001`. Retain both axes, evidence, writer decisions and links to revision tickets. Save follow-up reviews separately and link them to the earlier reports.

### Review findings and revisions

The writer can accept, reject or discuss each finding. Pathfinder automatically creates revision tickets only for accepted findings. Group accepted findings by underlying problem and preserve each finding’s review axis and evidence. Once the revisions are complete, review the affected material and dependent passages on both axes before proceeding. Standalone reviews leave ticket creation to the writer.

### Craft review reference

Use [CRAFT-REVIEW.md](../skills/review/CRAFT-REVIEW.md) for causality, stakes, the five-second moment, the relationship between opening and ending, surprise, and orientation in time and place. Apply these as prompts for judgment. A missing technique alone is never a finding.

### Creative Intent review reference

Use [CREATIVE-INTENT-REVIEW.md](../skills/review/CREATIVE-INTENT-REVIEW.md) to check the material against approved story facts, character psychology, world rules, narrative principles, creative decisions and continuity. Report Creative Intent findings separately from Craft findings so each can be evaluated on its own evidence.

## Agreed skill structure

Each skill has its own directory containing `SKILL.md` and `agents/openai.yaml`. Keep all behavioural instructions in `SKILL.md` so the skill works on any host that can read Markdown. Reserve `agents/` for optional platform metadata such as display names, short descriptions and invocation policies. Hosts can ignore this directory without losing any workflow instructions.

## When to offer a Creative Decision Record

Record established story facts in the Story Bible. Offer the writer a separate Creative Decision Record (CDR) for the reasoning only when all three conditions hold.

1. Reversing the decision would require substantial narrative revisions.
2. Without context, a future collaborator could question or unintentionally undermine the choice.
3. The writer weighed meaningful alternatives and chose one for specific reasons.

## Revising a recorded creative decision

When the writer changes a decision covered by a CDR, update the Story Bible and create a replacement CDR explaining the new choice. Under *Considered Options*, describe the previous approach and why the writer abandoned it. Then remove the superseded CDR from the active documentation. Preserve the superseded record in Git history when available or archive it in the workspace.

## Creative decision scope

A standalone story uses `docs/cdr/`. In a shared universe, the universe and each individual story maintain separate CDRs. Record a decision once at the level where it applies. Stories inherit universe-wide decisions, such as the rule that a single garden changes with each traveller. A choice specific to one story, such as the Healer remaining single at the end of her series, applies only to that story.

In a shared universe, universe records live in `docs/cdr/` and story records in `stories/<story>/docs/cdr/`. Create each directory with its first record. Each directory has its own sequence beginning at `0001`. See the [CDR format](../skills/story-modeling/CDR-FORMAT.md).

## Standalone story interviews

[Grill with Story Bible](../skills/grill-with-story-bible/SKILL.md) combines `grilling` and `story-modeling` in one interview without requiring a Pathfinder map.

## Project setup

Use the prompt-driven [setup-pathfinder skill](../skills/setup-pathfinder/SKILL.md) for each story project. Inspect existing material and conventions, summarize what is already in place, ask one unresolved setup question at a time and preview changes before writing. Preserve existing work when setup runs again.

Choose one authoritative workspace per project. A Git repository with a GitHub or GitLab remote uses that host’s issues for the map and tickets and keeps the story documents as Markdown in the repository, committed and pushed by the agent on the writer’s behalf. Without a remote, default to local Markdown. A team can instead run the entire workflow in a shared Google Drive folder using Google Docs, without Git, GitHub, local project files or a synchronized copy. Moving an existing Google Docs project to Git follows setup’s migration plan, approved by the writer before anything moves, and leaves the Drive files in place.

The selected workspace holds the project configuration, map, decision and revision tickets, Story Bible, optional Universe Bible, research, creative decision records, reviews, beat sheet and screenplay. Markdown paths in these notes describe the local layout. For Google Docs, use the corresponding shared documents and folders. Keep provider-specific operations in setup guidance and let the creative skills use the project’s configured locations.

### Project configuration

Setup mirrors `setup-matt-pocock-skills`. It settles four things in order: the issue tracker, the ticket label vocabulary, version control (Git projects only) and the story doc layout. It writes each one from a seed template in the skill folder: [GitHub](../skills/setup-pathfinder/issue-tracker-github.md), [GitLab](../skills/setup-pathfinder/issue-tracker-gitlab.md), [local](../skills/setup-pathfinder/issue-tracker-local.md) or [Google Docs](../skills/setup-pathfinder/issue-tracker-google-docs.md) issue tracker, [version control](../skills/setup-pathfinder/git.md), [ticket labels](../skills/setup-pathfinder/ticket-labels.md) and [story docs](../skills/setup-pathfinder/story-docs.md). The defaults are `docs/agents/issue-tracker.md`, `docs/agents/ticket-labels.md`, `docs/agents/git.md` and `docs/agents/story-docs.md` locally, and native Issue Tracker, Ticket Labels and Story Docs documents in Google Drive. Preserve agreed custom locations. The files read on their own, so the rules remain usable outside Pathfinder.

### Agent entry points

Local setup previews an `## Agent skills` block in the project’s existing `CLAUDE.md` or `AGENTS.md`, with Issue tracker, Ticket labels and Story docs subsections that each link their file. If neither exists, the writer chooses which file to create. Preserve unrelated instructions and other skills’ subsections on reruns. Google Docs projects use Pathfinder Configuration as their entry point, with the same three sections linking their documents. A `PATHFINDER.md` from an earlier setup is folded into the new files and kept as a pointer.

### Onboarding existing projects

For both local Markdown and Google Docs, inspect the project’s existing creative material and identify which documents already serve each Pathfinder role. Present the proposed mapping using current file paths or document links. Flag gaps, overlapping drafts and unclear sources of truth. Ask the writer to resolve ambiguities one at a time.

Preview the configuration and any proposed changes. Wait for the writer’s confirmation before writing. Reuse existing documents in place wherever practical, preserving names, locations and content. Avoid duplicate files or repeated setup work when the skill runs again.

### Creative decision history

During onboarding, classify individual decisions as current, superseded or unresolved using [the story document rules](../skills/setup-pathfinder/story-docs.md). Cite the writer’s approval and relevant revision evidence. Keep these classifications separate from ticket status and stage completion. Preserve older drafts and clarify ambiguous conflicts with the writer before adopting either version.

### Resuming an existing story

Setup identifies where the project’s documents live. Pathfinder uses the confirmed mapping to assess creative progress during charting. For each development stage, summarize what is complete, what is partial and what remains unresolved. Cite the supporting material and flag uncertainty. A later draft can coexist with gaps in earlier decisions.

Preserve existing work and propose a new or updated map showing unresolved decisions, dependencies and the earliest unresolved prerequisite to address. Ask the writer to confirm or correct the assessment, map and proposed starting point. Once confirmed, save the map and end charting. Resume with the agreed ticket in the next working session.

### Google Drive project layout

Mirror the local project structure inside one shared project folder. Keep Pathfinder Configuration, Map, Story Bible, Beat Sheet and standalone Screenplay as separate Google Docs at the project root as they become relevant. Use subfolders named Tickets, Research, Creative Decision Records and Reviews.

Give each ticket its own numbered Google Doc in Tickets, for example `0001 - Establish Story Foundation`. Query the ticket folder for open decisions; link resolved tickets from the Map using their descriptive titles. Keep the question or task, status, dependencies, assigned collaborator, discussion and resolution in the ticket document. Writers can work on independent tickets in parallel while each session stays focused on one ticket.

### Collaborator identity

During setup, identify the current writer using the local Git identity for Markdown projects, the signed-in GitHub or GitLab account for those trackers, or the authenticated Google account for Google Docs projects, when available. If the identity is unavailable, ambiguous or shared by several writers, ask for a preferred name that distinguishes the writer from other collaborators.

Use that writer’s identity for ticket assignments, handoffs and decision attribution. Reuse it in later sessions for the same writer. Resolve the active writer separately for each collaborator and never treat the person who configured the shared workspace as the default author for everyone. No Pathfinder account is required.

### Shared ticket lifecycle

Every tracker uses the same statuses. GitHub and GitLab derive them from the issue’s state, assignee and blocking links rather than storing them as labels.

| Status | Meaning |
| --- | --- |
| `blocked` | A prerequisite decision is still outstanding. |
| `open` | Prerequisites are satisfied and the ticket is available to claim. |
| `in-progress` | A collaborator has claimed the ticket. |
| `resolved` | The decision is confirmed or the task is complete, and the relevant documentation is current. |
| `out-of-scope` | The work was deliberately excluded from the current project. |

Before starting work, read the latest ticket and check its status, dependencies and assignee. Claim only an open, unassigned ticket. Record the collaborator’s name and claim time alongside the change to `in-progress`. Verify the saved claim before proceeding. Resume an existing claim only for its owner. Leave another collaborator’s claim intact.

### Unfinished tickets

Unfinished work keeps its claim. Before stopping, the owner adds a dated note to the ticket with confirmed decisions and the open question, and resumes from it later. Only the owner releases a claim (back to `open` or `blocked`) or transfers it to a named collaborator. Claims never expire because time has passed.

Lifecycle rules live in the [shared ticket rules](../skills/setup-pathfinder/ticket-rules.md); how each tracker stores them lives in its tracker file's Pathfinding operations, following `setup-matt-pocock-skills`.

## Coordinator

Use [Pathfinder](../skills/pathfinder/SKILL.md) and its [map format](../skills/pathfinder/MAP-FORMAT.md) to coordinate the planning workflow through approval of the reviewed beat sheet.

## Deferred decisions

### Q45 — Creative approval authority

Revisit whether collaborative projects should optionally designate a creative lead for certain decisions, such as changes to a protagonist’s transformation or shared world rules. This remains an open design question. It adds no approval requirements to the current workflow.


## Pre-production

[Pre-production](../skills/pre-production/SKILL.md) covers one approved episode, standalone sequence or explicitly selected scene. Confirm the breakdown before discovery. Reuse approved references and create only assets required now. Maintain a shared asset index and scene-specific preparation records. Follow the [provider rules](../skills/pre-production/PROVIDERS.md) for spending and production audio. Review the package before handoff. Production owns footage prompts and post-production owns music.
