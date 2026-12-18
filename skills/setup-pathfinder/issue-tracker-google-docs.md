# Issue tracker: Google Docs

The map and tickets for this project live as native Google Docs in the project's shared Drive folder. Use the host's authorized Google Drive and Docs integration for all operations. No local checkout, Git or synchronized Markdown copy is needed. Lifecycle, claims and handoffs follow Pathfinder's shared ticket rules; label strings come from the **Ticket Labels** doc.

## Conventions

- The map is a **Map** doc at the story root. Tickets are one native Doc per ticket in the story's **Tickets** folder, titled with the next available number and a descriptive title. The document ID is the ticket's identity.
- In a shared world, each story keeps its own Map and Tickets folder in its subfolder under **Stories**, with independent numbering per scope.
- Fields sit at the top of each ticket: Map, Type, Participation, Status, Assignee, Claimed (timestamp with time zone) and Blocked by (Doc links). The body holds the Question, then discussion, handoffs and resolution. Older tickets keep their existing equivalent fields.
- Link by stable Drive URL. Record planned items by parent folder and intended title until they exist, then update the link. Never identify a document by title alone when duplicates exist.
- **Writer identity**: use the authenticated Google account when available. If it's shared, unavailable or ambiguous, ask for a distinct preferred name. Resolve identity per collaborator in each session. Never store credentials in project documents.
- Before writing, reread the target. Use a revision-conditional update where supported and change only the relevant section. On conflict, reload and reconcile with the writer. Verify by reading the saved result back.
- Keep prior versions accessible. Archive superseded documents with a link to their replacement; never delete shared files or change sharing.

## When a skill says "publish to the issue tracker"

Create a native Google Doc in the story's Tickets folder with the next free number.

## When a skill says "fetch the relevant ticket"

Open the Doc by its link. The writer will normally give the ticket's title or link.

## Pathfinding operations

Used by `/pathfinder`. The **map** is a Doc with one **child** Doc per ticket.

- **Map**: the **Map** doc (the Destination / Notes / Decisions so far / Not yet specified / Out of scope body).
- **Child ticket**: a Doc in the Tickets folder whose Map field links the map, with the question in the body. The Type field records the `pathfinder:<type>` label; the Participation field records who must take part.
- **Blocking**: Docs have no native dependencies, so the Blocked by field holds links to the blocking ticket Docs. Create tickets first, then add the real links in a second pass; flag a cycle or a missing target instead of guessing. A ticket is unblocked when every ticket it lists is resolved.
- **Frontier query**: list the story's Tickets folder for planning tickets belonging to this map (use the selected story, and legacy map links when older tickets lack a Map field). Exclude screenplay, episode and production tickets. Drop any that are blocked or claimed. Order by agreed priority, then ticket number. An existing Active tickets list is not authoritative.
- **Claim**: reread the ticket, then set Status, Assignee and Claimed together with a revision-conditional update before any work, and verify the saved record.
- **Resolve**: record the answer and a dated handoff in the ticket, set the resolved status, then add a context pointer (gist + link) to the Map's Decisions so far. Recheck tickets that depended on it. Incomplete or paused work keeps its claim and latest handoff.
