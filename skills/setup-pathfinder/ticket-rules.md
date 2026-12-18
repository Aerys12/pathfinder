# Shared ticket rules

The lifecycle every Pathfinder ticket shares: planning, screenplay and pre-production. How each step is stored (fields, links, queries, conditional writes) lives in the configured tracker's operations section; label strings live in the ticket labels file.

## Statuses

- `blocked`: a prerequisite is still outstanding.
- `open`: every prerequisite is satisfied; the ticket can be claimed.
- `in-progress`: a writer has claimed it.
- `resolved`: the decision is confirmed or the task done, with the answer recorded in the ticket.
- `out-of-scope`: deliberately excluded; record why. Reopening the subject needs a new effort the writer asks for.

## Claiming

The assignee is the claim. Claim only an open, unassigned ticket whose prerequisites are satisfied: set the status, owner and time together, then verify the saved claim before any work. If verification fails, stop and resolve the conflict. Leave another writer's claim intact.

Unfinished work keeps its claim. Before stopping, add a dated note to the ticket with confirmed decisions and the open question; the owner resumes from it. Only the owner releases a claim (returning the ticket to `open` or `blocked`) or transfers it to a named writer. Claims never expire because time has passed.

## Participation

**Writer needed** means completion needs the writer's choice, reaction or approval. The agent may prepare options but never answers for the writer; record their answer in their own terms. **Agent can proceed** means a self-contained, verifiable task. Participation is independent of the assignee.

Progress lives in tickets, never in the map's Notes. Save a confirmed project fact, such as an episode's publication, with attribution in its own record.

## Screenplay work

For draft-screenplay, apply the same lifecycle to screenplay tickets and their reviews and revisions, but skip the planning map. Find these tickets by their linked source in the configured ticket folder, select them in screenplay story order, and record resolutions and links in the tickets. Check the planning handoff for approval.

## Pre-production work

Apply the screenplay lifecycle to preparation, readiness and revision tickets. Use the active preparation document for queue order, dependencies and resolution links. Check current scope before claiming. Keep these assignments outside planning and screenplay queues.
