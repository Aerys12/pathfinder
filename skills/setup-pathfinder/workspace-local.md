# Local Markdown workspace

Use a writer-selected directory. Git is optional. Read existing guidance and configuration before choosing paths. Use the current project’s Git author name if available. Ask for a distinct preferred name if unknown, shared or ambiguous. Remember it per writer when supported. Never make one person the shared default.

Save the configuration as `PATHFINDER.md` at the project root unless an existing equivalent is confirmed. Use relative paths so the directory can move. Adapt this starting layout to actual project files.

| Role | Default location |
| --- | --- |
| Map | `MAP.md` |
| Tickets | `tickets/` |
| Story Bible | `STORY-BIBLE.md` |
| Beat sheet | `BEAT-SHEET.md` |
| Screenplay | `SCREENPLAY.md` (series master), with individual scripts under `screenplays/` |
| Creative decision records | `docs/cdr/` |
| Reviews | `docs/reviews/` |
| Research | `docs/research/` |

For a shared world, keep configuration, `UNIVERSE-BIBLE.md`, shared research and universe decisions at the root. Put story-specific material under `stories/<story>/`. Keep independent ticket and decision numbering per scope.

After approval, save the [story document rules](story-docs.md) at `docs/agents/story-docs.md` or the confirmed equivalent. Link the guide from `PATHFINDER.md` using a relative path. Use the [configuration template](project-config.md) and [local ticket rules](issue-tracker-local.md). Verify relative links from the containing document. When updating a file, re-read it and preserve other writers’ changes.

## Agent instructions

Inspect root-level `CLAUDE.md` and `AGENTS.md` before the preview. Select the existing file. When both exist, prefer `CLAUDE.md` following the original setup convention, unless the project already maintains its Pathfinder block in the other file. If neither exists, ask the writer which one to create. Never create a second file alongside an existing one.

If the chosen file is a symlink, preserve the link and preview the resolved target. Edit the target only within the confirmed project scope. Flag broken links or targets outside that scope before editing.

Preview this block with the actual confirmed paths, relative to the instructions file. Replace the sample paths for custom layouts.

```markdown
## Agent skills

### Pathfinder

Before story work, read the [project configuration](PATHFINDER.md) for workspace and ticket conventions. Follow the [story document rules](docs/agents/story-docs.md) when reading or changing creative material.
```

After confirmation, reread the file. Reuse an existing `## Agent skills` section and update only its `### Pathfinder` subsection. Preserve custom instructions and other skills. Add missing headings only once. If the proposed text already matches, skip the write. If concurrent edits conflict with the preview, reconcile them before writing.

Reopen the selected entry point. Verify both links reach the confirmed documents and check that setup introduced no duplicate headings or unrelated edits.
