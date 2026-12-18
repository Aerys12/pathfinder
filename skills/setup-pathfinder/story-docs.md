# Story Docs

How the story skills, and any other session working on this project, should consume its story documentation.

## Before creative work, read these

1. **The `## Agent skills` block** (or the **Pathfinder Configuration** doc) to identify the current story and where its documents live. Follow the project's mapping when it differs from the layout below; one role can span several files.
2. **The map and active ticket** when available. Open only the supporting material the task needs.
3. **The Story Bible** sections relevant to the task, and **`GLOSSARY.md`**. In a shared world, also read the applicable Universe Bible entries; `GLOSSARY-MAP.md` points at one `GLOSSARY.md` per story. A series following one overarching journey shares a single Story Bible.
4. **`docs/cdr/`**: CDRs that touch the area, at both story and universe level. Read the current outline, screenplay passages or approved decisions when continuity needs checking.

If any of these don't exist yet, **proceed quietly**. Don't flag their absence or create them upfront; `story-modeling` and the other story skills create them when something is ready to write. If a known document is inaccessible, name the gap and pause only work that depends on it. Never create a duplicate to get around missing access.

## File structure

Standalone story (most projects, including a series about one ongoing journey):

```
/
├── MAP.md
├── tickets/
├── STORY-BIBLE.md
├── GLOSSARY.md
├── BEAT-SHEET.md
├── SCREENPLAY.md                    ← series master index
├── screenplays/                     ← individual episode scripts
└── docs/
    ├── cdr/
    │   ├── 0001-reveal-the-ending-first.md
    │   └── 0002-keep-the-narrator-anonymous.md
    ├── research/
    └── reviews/
```

Shared world (presence of `GLOSSARY-MAP.md` at the root):

```
/
├── GLOSSARY-MAP.md
├── UNIVERSE-BIBLE.md
├── docs/
│   ├── cdr/                         ← universe-wide decisions
│   └── research/                    ← shared research
└── stories/
    ├── first-story/
    │   ├── MAP.md
    │   ├── tickets/
    │   ├── STORY-BIBLE.md
    │   ├── GLOSSARY.md
    │   └── docs/cdr/                ← story-specific decisions
    └── second-story/
        └── …
```

In a Google Docs workspace the same roles are native Docs (Map, Story Bible, Glossary, Beat Sheet, Screenplay) and folders (Tickets, Screenplays, Research, Creative Decision Records, Reviews), with a **Stories** folder holding one subfolder per story in a shared world. Keep ticket and decision numbering independent per scope.

## Use the writer's vocabulary

When your output names a story concept (in a ticket title, a draft, a review, discussion), use the established name, spelling and term as defined in `GLOSSARY.md` and the Story Bible. Don't drift to synonyms. If a new term might refer to an existing concept, check its meaning before adding it. Preserve ambiguity the writer intends for the audience.

Treat confirmed entries as established creative knowledge. A draft's existence or date does not establish approval. Keep character beliefs apart from world facts, and keep hypothetical examples, research findings and suggestions outside canon until the writer adopts them.

## Trace creative decisions

Classify each relevant decision at its actual scope, such as a scene, an episode ending or a universe rule. Cite the writer's approval, confirmed record or revision that supports the classification. Use accessible revision history to trace changes. Never infer approval from a filename, timestamp or draft order alone.

- **Current** means the writer confirmed the choice and no confirmed replacement applies.
- **Superseded** means a confirmed later decision replaced this choice in the same scope. Link the replacement and keep the earlier version as history. Other decisions in the same draft can still apply.
- **Unresolved** means the choice is open, evidence is insufficient or competing approvals can't be reconciled. Name the competing sources and ask the writer one focused question before adopting a version.

A newer proposal alone leaves the existing approval in force; mark the proposed change unresolved. If conflicting approvals leave no clear winner, keep the source records and leave the point open. Use only current decisions as creative constraints. These labels describe decisions, independently of ticket status.

## Flag CDR conflicts

If your output contradicts established material or an existing CDR, surface it explicitly rather than silently overriding: name the entry or CDR, say what would change, check whether other stories are affected, and ask the writer which direction to follow. Keep the existing decision in force while the conflict is open.

> _Contradicts CDR-0002 (keep the narrator anonymous), but worth reopening because…_

## Keep each decision in its proper place

Record confirmed facts in the right Bible, shared facts once at universe level, terms in `GLOSSARY.md`, open decisions in tickets and significant reasoning in CDRs. Keep research in topic notes and reviews in separate numbered reports. Preserve existing drafts and writer edits. When a document is created or moved, update the `## Agent skills` block or Pathfinder Configuration and check its links.
