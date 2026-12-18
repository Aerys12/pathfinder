---
name: pathfinder
description: Plan a film or serialized story as a shared map of decision tickets, or resume a named map or ticket, resolving one at a time until the writer approves the beat sheet. For explicitly requested downstream work, route to the relevant bundled guide.
---

For an explicitly requested downstream stage or specialist guide, use that guide directly (see [Finish and hand off](#finish-and-hand-off)). Otherwise:

A loose story idea has arrived, too big for one agent session, and wrapped in fog: the way from here to the **destination** isn't visible yet. Pathfinding is about finding that way, not charging at the destination. This skill charts the way as a **shared map** on the project's issue tracker, then works its **decision tickets** (questions whose resolution is a decision, not slices of a build to execute) one at a time until the route is clear.

The destination is a writer-approved beat sheet: the seven structural landmarks paired with the story events that fulfill them. Name the story and scope first; it shapes every ticket. [Story-modeling](../story-modeling/SKILL.md) establishes the foundation and character profiles; [seven-point-story-structure](../seven-point-story-structure/SKILL.md) guides the landmark–event pairs; [review](../review/SKILL.md) checks the sheet before approval. Use these in the map's Notes rather than inventing another planning framework.

## Plan, don't do

Pathfinder is **planning** by default: each ticket resolves a decision, and the map is done when the way is clear, with nothing left to decide before someone goes and does the thing. The pull to just do the work is usually the signal you've reached the edge of the map and it's time to hand off. An effort can override this in its **Notes**, carrying execution into the map itself, but absent that, produce decisions, not deliverables.

## Refer by name

Every map and ticket is an issue, so it has a **name**: its title. In everything the human reads (narration, the map's Decisions-so-far), refer to it by that name, never by a bare id, number, or slug. A wall of `#42, #43, #44` is illegible; names read at a glance. The id and URL don't vanish; a name wraps its link, but they ride _inside_ the name, never stand in for it.

## The Map

The map is a single issue on this project's issue tracker, labelled `pathfinder:map`, the canonical artifact. Its tickets are child issues of the map.

The map is an **index**, not a store. It lists the decisions made and points at the tickets that hold their detail; a decision lives in exactly one place, its ticket, so the map never restates it, only gists it and links.

**Where the map, its child tickets, blocking, and frontier queries physically live is tracker-specific.** Read the project's configuration. If it has not been set up, use [setup-pathfinder](../setup-pathfinder/SKILL.md). Consult the [Google Docs](../setup-pathfinder/issue-tracker-google-docs.md) or [local Markdown](../setup-pathfinder/issue-tracker-local.md) tracker and [shared ticket rules](../setup-pathfinder/ticket-rules.md) for how this project expresses them. If no tracker has been provided, default to local Markdown.

### The map body

The whole map at low resolution, loaded once per session. Open tickets are **not** listed: they are open child issues, found by query.

```markdown
## Destination

<the story, scope and beat sheet this effort is finding its way to. One or two lines; every session orients to it before choosing a ticket.>

## Notes

<story; skills every session should consult; standing preferences; links to Story Bible, prior decisions, existing drafts and released episodes>

## Decisions so far

<!-- the index: one line per closed ticket, enough to judge relevance, then zoom the link for the detail the ticket holds -->

- [<closed ticket title>](link): <one-line gist of the answer>

## Not yet specified

<!-- see "Fog of war": in-scope fog you can't ticket yet; graduates as the frontier advances -->

## Out of scope

<!-- see "Out of scope": work ruled beyond the destination; closed, never graduates -->
```

### Tickets

Each ticket is a **child issue** of the map; the tracker's issue id is its identity. Its body is the question, sized to one 100K token agent session:

```markdown
## Question

<the decision or investigation this ticket resolves>
```

Each ticket carries a `pathfinder:<type>` label, one of `research`, `prototype`, `grilling`, `task` (see [Ticket Types](#ticket-types)). `pathfinder:` labels identify planning decisions, never production work. For existing trackers, interpret foundation/character/structure/beat-sheet/review/decision/revision as grilling and rough-draft as prototype. Keep existing ticket identities and history.

A session **claims** a ticket by assigning it to the writer driving the map, **first**, before any work, so concurrent sessions skip it. That assignee _is_ the claim: an open, unassigned ticket is unclaimed.

Blocking uses the tracker's **native** dependency relationship: essential because it renders the frontier _visually_ in the tracker's own UI, so the human sees what's takeable without opening the map. Only a tracker that lacks native blocking falls back to a body convention. A ticket is **unblocked** when every ticket blocking it is closed; the **frontier** is the open, unblocked, unclaimed children, the edge of the known.

The answer isn't part of the question; it's recorded on resolution (see [Work through the map](#work-through-the-map)). Assets created while resolving a ticket are linked from the issue, not pasted in.

## Ticket Types

Every ticket is either **HITL** (human in the loop, worked _with_ a human who speaks for themselves) or **AFK**, driven by the agent alone. A HITL ticket only resolves through that live exchange; the agent never stands in for the human's side of it (a grilling agent that answers its own questions has broken this).

- **Research** (AFK): Reading documentation, source material, or trusted research to surface a fact a decision waits on. Resolved by a subagent that consults [research](../research/SKILL.md), or directly when delegation is unavailable. Use when knowledge outside the existing project records is required.
- **Prototype** (HITL): Use [screenwriting](../screenwriting/SKILL.md) for an exploratory scene or alternative, then discuss it with the writer. Link the prototype as an asset, not canon. Use when "how should this story feel or play" is the key question.
- **Grilling** (HITL): Conversation. The default case. Always consult [grilling](../grilling/SKILL.md) and [story-modeling](../story-modeling/SKILL.md).
- **Task** (HITL or AFK): Manual work that must happen before a _decision_ can be made: nothing to decide, prototype, or research, but the discussion is blocked until it's done. Locating an existing draft, obtaining access to story material, or comparing an existing episode with its planning record. This is the one type that _does_ rather than decides, and it earns its place by unblocking a decision, not by delivering the destination. The agent drives it alone where it can (AFK); otherwise it hands the human a precise checklist (HITL). Resolved when the work is done; the answer records what was done and any resulting facts (document locations, links, verified earlier work) later tickets depend on.

## Fog of war

The map is _deliberately_ incomplete: don't chart what you can't yet see. Beyond the live tickets lies the **fog of war**: the dim view of decisions and investigations you can tell are coming but can't yet pin down, because they hang on questions still open. Resolving a ticket clears the fog ahead of it, graduating whatever's now specifiable into fresh tickets, one at a time, until the way to the destination is clear and no tickets remain.

The map's **Not yet specified** section is where that dim view is written down: the suspected question, the area to revisit later. It's the undiscovered frontier _toward_ the destination: everything here is in scope, just not sharp enough to ticket. Write as loosely or as fully as the view allows; it doubles as a signpost for collaborators reading where the effort is headed.

**Fog or ticket?** The test is whether you can state the question precisely now, _not_ whether you can answer it now.

- **Ticket when** the question is already sharp, even if it's blocked and you can't act on it yet.
- **Not yet specified when** you can't yet phrase it that sharply. Don't pre-slice the fog into ticket-sized pieces: it's coarser than a ticket, and one patch may graduate into several tickets, or none, once the frontier reaches it.

**Not yet specified** excludes what's already decided (Decisions so far), what's already a live ticket, and what's out of scope (the next section).

## Out of scope

Fog only ever gathers _toward_ the destination. The destination fixes the scope, so work beyond it is **out of scope**: it isn't fog, and it doesn't belong in **Not yet specified**. It gets its own **Out of scope** section on the map: work you've consciously ruled out of _this_ effort. Scope, not sharpness, lands it here.

Out-of-scope work never graduates (the frontier stops at the destination), so it returns only if the destination is redrawn, and then as a fresh effort, not a resumption.

Ruling something out of scope is a scoping act, not a step on the route. When a ticket that already exists turns out to sit past the destination (mis-scoped in while charting, or exposed by a resolution), **close it** (a closed ticket is unambiguously off the frontier) and leave one line in the **Out of scope** section: the gist plus why it's out of scope, linking the closed ticket. It stays out of **Decisions so far**, which records the route actually walked; a scope boundary isn't a step on it.

## Invocation

Two modes. Either way, **never resolve more than one ticket per session**, with the exception of research tickets.

### Chart the map

User invokes with a loose idea.

1. **Name the destination.** Consult [grilling](../grilling/SKILL.md) and [story-modeling](../story-modeling/SKILL.md) to pin down the story and beat sheet this map is finding its way to. The destination fixes the scope, so it's settled first.
2. **Map the frontier.** Inspect the existing Story Bible, decisions and released work first; reuse confirmed facts. Grill again, **breadth-first** this time: fan out across the whole space rather than deep on any one thread, surfacing the open decisions and the first steps takeable now. **If this surfaces no fog** (the way to the destination is already clear, the whole journey small enough for one session), you don't need a map. Stop and ask the user how they'd like to proceed.
3. **Create the map** (label `pathfinder:map`): Destination and Notes filled in, Decisions-so-far empty for a new story (linked existing decisions for existing work), the fog sketched into **Not yet specified**.
4. **Create the tickets you can specify now** as child issues of the map, then wire blocking edges in a **second pass** (issues need ids before they can reference each other). Write cross-references in that pass too, with real ids: a placeholder `#<n>` auto-links to an unrelated issue. Wiring sorts them into the frontier and the blocked; everything you can't yet specify stays in the fog: the **Not yet specified** section.
5. **Fire the research subagents.** For each unblocked `research` ticket you just created, when supported spin up a subagent with a fresh context window that consults [research](../research/SKILL.md) to resolve it in parallel, capturing its findings in the configured research location with a context pointer from the ticket.
6. Stop: charting is one session's work; it hand-resolves nothing.

### Work through the map

User invokes with a map (link or path). A ticket is **optional**: without one, you pick the next decision, not the user.

1. Load the **map**: the low-res view, not every ticket body. Read its Notes and any existing Current project state; do not ask again about settled facts.
2. Choose the ticket. If the user named one, use it if eligible. Otherwise resume the writer's claimed unfinished ticket from its latest handoff or take the first frontier ticket in order. **Claim it**: assign it to the writer before any work; check dependencies and ownership first. If it is blocked or owned by another writer, report that rather than silently switching.
3. Resolve it as the type its `pathfinder:<type>` label names (see [Ticket Types](#ticket-types)). Read the label, not just the question; trackers without native labels store it as a ticket field. **Zoom as needed**: fetch the full body of any related or closed ticket on demand; consult whichever skills the `## Notes` block names. If in doubt, consult [grilling](../grilling/SKILL.md) and [story-modeling](../story-modeling/SKILL.md).
4. Record the resolution: write the answer in a **resolution comment** (or the ticket's resolution section), **close** the issue, and **add a context pointer** under the map's `## Decisions so far` heading. Link the confirmed Story Bible or beat sheet changes from the ticket.
5. Add newly-surfaced tickets (create-then-wire); graduate any fog the answer has made specifiable, clearing each graduated patch from **Not yet specified** so it lives only as its new ticket. If the answer reveals that a ticket (this one or another) sits beyond the destination, **rule it out of scope** rather than resolving it on the route. If the decision invalidates other parts of the map, update or close those tickets without erasing confirmed history.

The user may run unblocked tickets in parallel, so expect other sessions to be editing the tracker concurrently.

## Finish and hand off

The map is complete when the seven landmark–event pairs have been reviewed with [review](../review/SKILL.md) and approved by the writer. Record the approved beat sheet and review links in the approval ticket and index that decision. Stop before screenplay drafting.

At the end of charting or a ticket session, use the [fresh-chat handoff](../setup-pathfinder/ticket-rules.md#session-close): what was saved, the next eligible ticket, and one copyable prompt to resume the same map or continue from the approved sheet.

For explicit downstream requests, consult [draft-screenplay](../draft-screenplay/SKILL.md), [to-episodes](../to-episodes/SKILL.md), or [pre-production](../pre-production/SKILL.md) directly. They are separate workflows; do not start them while charting or resolving a planning ticket. For a named specialist, use its own skill.
