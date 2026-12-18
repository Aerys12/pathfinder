# CDR Format

Creative Decision Records (CDRs) live in `docs/cdr/` and use sequential numbering: `0001-slug.md`, `0002-slug.md`, etc. In a shared world, use the universe root for shared decisions and the story root for story-specific decisions.

Create the directory lazily, when the first CDR is needed.

## Template

```md
# {Short title of the decision}

{1–3 sentences: what's the context, what did we decide, and why?}
```

A single paragraph is enough. Capture the choice and the writer's reason for making it.

## Optional sections

Most CDRs need neither section.

- **Considered Options**: include rejected alternatives worth remembering.
- **Consequences**: include downstream effects a future writer might otherwise miss.

## When a decision changes

The Story Bible records what is established. A CDR explains why. When the writer replaces a recorded choice, update the affected planning material and write a new CDR. List the old approach and why it was dropped under **Considered Options**. Retire the old record once the replacement is saved. In Git, delete it and rely on history. In Google Drive, retain an archived copy. Retire records that no longer meet the criteria below.

## Numbering

Scan the relevant `docs/cdr/` for the highest existing number and increment by one.

## When to offer a CDR

All three must be true:

1. **Hard to reverse**: changing the choice later would require meaningful rework.
2. **Surprising without context**: a future collaborator would reasonably wonder why the story takes this approach.
3. **The result of a real trade-off**: the writer weighed genuine alternatives and chose one for specific reasons.

Skip the record if any condition is missing.

### What qualifies

- **Narrative structure.** Revealing the ending first when the reason for giving up suspense matters later.
- **Relationships between stories.** Choosing how two stories share events when either could work independently.
- **Choices that are costly to reverse.** A viewpoint restriction that shapes every episode.
- **Boundaries and scope.** Which story can reveal a shared character's history and why.
- **Deliberate departures from expectation.** Leaving a central question open when a future writer might assume it needs an answer.
- **Constraints invisible on the page.** A prior creative commitment that rules out an otherwise plausible ending.
- **Rejected alternatives.** A discarded structure whose appeal makes it likely to be proposed again.
