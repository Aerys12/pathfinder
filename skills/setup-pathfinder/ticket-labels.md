# Ticket Labels

The story skills speak in terms of canonical ticket labels: statuses, types and participation. This file maps those labels to the actual strings used in this project's tracker.

| Label in Pathfinder    | Label in our tracker   | Meaning                                                        |
| ---------------------- | ---------------------- | -------------------------------------------------------------- |
| `open`                 | `open`                 | Ready to claim once unassigned and unblocked                   |
| `blocked`              | `blocked`              | Waiting on an unresolved prerequisite                          |
| `in-progress`          | `in-progress`          | Claimed by a writer; work under way or paused                  |
| `resolved`             | `resolved`             | Decision confirmed or task done, with the answer recorded      |
| `out-of-scope`         | `out-of-scope`         | Deliberately excluded from this map; never graduates           |
| `pathfinder:map`       | `pathfinder:map`       | The map that indexes this effort's tickets                     |
| `pathfinder:research`  | `pathfinder:research`  | Gather a fact a decision waits on (agent alone)                |
| `pathfinder:prototype` | `pathfinder:prototype` | Try an exploratory scene, then discuss it with the writer      |
| `pathfinder:grilling`  | `pathfinder:grilling`  | Settle a decision in conversation with the writer              |
| `pathfinder:task`      | `pathfinder:task`      | Do the manual work that unblocks a decision                    |
| `Writer needed`        | `Writer needed`        | Needs the writer's creative choice, reaction or approval       |
| `Agent can proceed`    | `Agent can proceed`    | Self-contained and verifiable; the agent may finish it alone   |

On GitHub and GitLab, `open`, `blocked`, `in-progress` and `resolved` are read from the issue itself (state, blocking links, assignee), not from labels; only `out-of-scope`, the `pathfinder:` types and the participation values are created as labels. Local Markdown and Google Docs store every row as a field.

When a skill mentions a label (e.g. "mark the ticket blocked"), use the corresponding string from this table.

Older tickets: read `foundation`, `character`, `structure`, `beat-sheet`, `review`, `decision` and `revision` types as `pathfinder:grilling`, and `rough-draft` as `pathfinder:prototype`. Keep their existing identities and history.

Edit the right-hand column to match whatever vocabulary you actually use.
