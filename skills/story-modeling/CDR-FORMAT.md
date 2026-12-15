# Creative Decision Record format

A Creative Decision Record (CDR) explains why the writer made a significant choice. The Story Bible holds the current story facts.

## When to offer a record

Offer a CDR only when all three conditions hold.

- Reversing the choice would require substantial narrative revisions.
- Without the reasoning, a future collaborator could question or accidentally undo the choice.
- The writer weighed genuine alternatives and chose one for specific reasons.

## Scope and numbering

Keep a single record at the level where the decision applies.

| Scope | Directory relative to the production root | Example |
| --- | --- | --- |
| Standalone story (default) | `docs/cdr/` | `0001-reveal-the-ending-first.md` |
| Shared universe | `docs/cdr/` | `0001-time-travel-has-a-cost.md` |
| Story within a shared universe | `stories/<story>/docs/cdr/` | `0001-keep-the-narrator-anonymous.md` |

In a shared universe, consult the shared records alongside the story's own records. Stories inherit universe decisions without copying the files.

Create each directory when its first record is needed. Number records independently within each directory. Start at `0001`, then add one to the highest existing number in that directory. Use a four-digit prefix and a short descriptive slug.

## Template

```markdown
# <Decision title>

<In one to three sentences, describe the context, the choice and why the writer made it.>
```

Add **Considered Options** when a rejected alternative is worth remembering. Add **Consequences** when the choice has implications that a future writer might miss. Use the writer's actual reasoning. Ask for clarification if it is unclear.

## Replacing a record

When the writer revises a recorded decision, update the Story Bible and write a new CDR using the next number. Include the previous approach and the reason for moving away from it under **Considered Options**. Remove the superseded file after writing the replacement. Git retains the earlier version.
