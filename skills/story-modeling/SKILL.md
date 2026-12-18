---
name: story-modeling
description: Build and sharpen a project's story model. Use when discussing story terminology, writing or editing a STORY-BIBLE.md, or recording or editing a Creative Decision Record (CDR).
---

# Story Modeling

Actively build and sharpen the project's story model as you write. This is the *active* discipline: challenging terms, inventing edge-case scenarios, and writing established story facts and decisions down the moment they crystallise. (Merely *reading* `STORY-BIBLE.md` for continuity is not this skill: that's a one-line habit any skill can do. This skill is for when you're changing the model, not just consuming it.)

## File structure

Most projects follow a single story, including a story told across several episodes:

```
/
├── STORY-BIBLE.md
└── docs/
    └── cdr/
        ├── 0001-reveal-the-ending-first.md
        └── 0002-keep-the-narrator-anonymous.md
```

If a `UNIVERSE-BIBLE.md` exists at the root, multiple stories share a world. The Universe Bible holds what they share:

```
/
├── UNIVERSE-BIBLE.md
├── docs/
│   └── cdr/                          ← universe-wide decisions
└── stories/
    ├── first-story/
    │   ├── STORY-BIBLE.md
    │   └── docs/cdr/                 ← story-specific decisions
    └── second-story/
        ├── STORY-BIBLE.md
        └── docs/cdr/
```

Create files lazily: only when you have something to write. If no `STORY-BIBLE.md` exists, create one when the first story fact is established. If no `docs/cdr/` exists, create it when the first CDR is needed.

## During the session

### Challenge against the Story Bible

When the writer uses a term that conflicts with the existing language in `STORY-BIBLE.md`, call it out immediately. "Your Story Bible defines a 'visitor' as someone the garden invites, but you just called someone who wandered in a visitor. Does entering make them a visitor?"

### Sharpen fuzzy language

When the writer uses vague or overloaded terms, propose a precise canonical term. "You're saying she 'knows' he left. Has she found out, or does she suspect? If she's still waiting for proof, I'd call that suspicion."

### Discuss concrete scenarios

When relationships between characters or world rules are being discussed, stress-test them with specific scenarios. Invent scenarios that probe edge cases and force the writer to be precise about the boundaries between concepts.

### Cross-reference with the story

When the writer states how something works, check whether the approved outline, screenplay or published episode agrees. If you find a contradiction, surface it: "You said only invited visitors can see the garden, but in the published episode a passerby sees it from the road. Does the invitation govern who can see the garden or who can enter it?"

### Update STORY-BIBLE.md inline

When the writer settles a story fact, update `STORY-BIBLE.md` right there. Don't batch these up: capture them as they happen. Use the format in [STORY-BIBLE-FORMAT.md](./STORY-BIBLE-FORMAT.md).

`STORY-BIBLE.md` should be totally devoid of production details. Do not treat `STORY-BIBLE.md` as a screenplay, a scratch pad, or a repository for production decisions. It is the record of what the writer has established about the story.

### Offer CDRs sparingly

Only offer to create a CDR when all three are true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If any of the three is missing, skip the CDR. Use the format in [CDR-FORMAT.md](./CDR-FORMAT.md).
