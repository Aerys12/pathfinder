# Local Markdown tickets

Read the [shared ticket rules](ticket-rules.md). Use the configured map and ticket folder. Defaults are `MAP.md` and `tickets/` relative to the story root.

- Create the folder with its first ticket. Start at `0001-establish-story-foundation.md` or the next available number and use a descriptive slug. Create without overwriting. On a collision, rescan and retry.
- Link the title from the map using a relative link. Use relative links between tickets for dependencies. Verify targets from each file’s own directory.
- To claim or change a ticket, reread it and apply the shared rules. Use locking or a conditional write when available. Check the saved owner and status. Independent checkouts cannot guarantee exclusive ownership. Coordinate with other writers before proceeding if the current state cannot be verified.
- When closing a ticket, update the map and recheck dependent tickets. Preserve unrelated edits and any discussion history.
