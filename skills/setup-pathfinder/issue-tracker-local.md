# Issue tracker: Local Markdown

The map and tickets for this project live as Markdown files in this folder. Git is optional; when the folder is a Git repository, commit and push as described in `git.md`. Lifecycle, claims and handoffs follow Pathfinder's shared ticket rules; label strings come from `ticket-labels.md`.

## Conventions

- The map is `MAP.md` at the story root. Tickets are one file per ticket at `tickets/<NN>-<slug>.md`, numbered from `01` with a descriptive slug, never a single combined tickets file. The path is the ticket's identity. Create without overwriting.
- In a shared world, each story keeps its own `stories/<story>/MAP.md` and `stories/<story>/tickets/`, with independent numbering per scope.
- Fields sit as lines near the top of each ticket: `Map:`, `Type:`, `Participation:`, `Status:`, `Assignee:`, `Claimed:` (timestamp with time zone) and `Blocked by:`. The body holds `## Question`, then discussion, handoffs and resolution. Older tickets keep their existing equivalent fields.
- Discussion and dated handoffs append to the bottom under a `## Comments` heading; preserve earlier history.
- Link with relative paths so the folder can move, and check them from the containing file.
- **Writer identity**: use the Git author name if available. Ask for a distinct preferred name if unknown, shared or ambiguous; remember it per writer where supported. Never make one person the shared default.
- Before changing a file, reread it and preserve other writers' changes.

## When a skill says "publish to the issue tracker"

Create a new file under `tickets/` with the next free number (creating the folder if needed).

## When a skill says "fetch the relevant ticket"

Read the file at the referenced path. The writer will normally give the ticket's title, path or number.

## Pathfinding operations

Used by `/pathfinder`. The **map** is a file with one **child** file per ticket.

- **Map**: `MAP.md` (the Destination / Notes / Decisions so far / Not yet specified / Out of scope body).
- **Child ticket**: `tickets/NN-<slug>.md` with a `Map:` line linking the map and the question in the body. A `Type:` line records the `pathfinder:<type>` label; a `Participation:` line records who must take part.
- **Blocking**: a `Blocked by:` line of relative links to the blocking tickets. Create tickets first, then add the real links in a second pass; flag a cycle or a missing target instead of guessing. A ticket is unblocked when every ticket it lists is resolved.
- **Frontier**: scan `tickets/` for files belonging to this map (use the selected story, and legacy map links when older tickets lack a `Map:` line) that are open, unblocked and unclaimed. Exclude screenplay, episode and production tickets. Order by agreed priority, then ticket number.
- **Claim**: reread the ticket, then set `Status`, `Assignee` and `Claimed` together and save before any work. Lock or write conditionally when possible, and verify the saved state.
- **Resolve**: append the answer and a dated handoff, set the resolved status, then add a context pointer (gist + link) to the map's Decisions so far in `MAP.md`. Recheck tickets that depended on it.
