# Local Markdown workspace

Use a writer-selected directory. Git is optional. Read existing guidance and configuration before choosing paths. Use the current project’s Git author name if available. Ask for a distinct preferred name if unknown, shared or ambiguous. Remember it per writer when supported. Never make one person the shared default.

Save the configuration as `PATHFINDER.md` at the project root unless an existing equivalent is confirmed. Use relative paths so the directory can move. Adapt this starting layout to actual project files.

| Role | Default location |
| --- | --- |
| Map | `MAP.md` |
| Tickets | `tickets/` |
| Story Bible | `STORY-BIBLE.md` |
| Scene outline | `SCENE-OUTLINE.md` |
| Screenplay | `SCREENPLAY.md` |
| Creative decision records | `docs/cdr/` |
| Reviews | `docs/reviews/` |
| Research | `docs/research/` |

For a shared world, keep configuration, `UNIVERSE-BIBLE.md`, shared research and universe decisions at the root. Put story-specific material under `stories/<story>/`. Keep independent ticket and decision numbering per scope.

After approval, save the [story document rules](story-docs.md) at `docs/agents/story-docs.md` or the confirmed equivalent. Link the guide from `PATHFINDER.md` using a relative path. Use the [configuration template](project-config.md) and [local ticket rules](issue-tracker-local.md). Verify relative links from the containing document. When updating a file, re-read it and preserve other writers’ changes.
