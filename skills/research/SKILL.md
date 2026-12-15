---
name: research
description: Investigate a question using high-trust sources and document findings in Markdown. Use for external fact-finding, verification or background research.
---

# Research

Establish what the evidence supports about the question. Keep the writer's creative decisions separate from the findings.

## Investigation

1. Identify the question, scope and decision it informs. Check the project's shared research library first. Reuse relevant, reliable findings and investigate gaps or outdated claims.
2. When background agents are available, delegate the investigation to one with a fresh context. Provide the question, scope, relevant notes and these instructions. Otherwise, conduct the research directly.
3. Trace factual claims to primary sources wherever possible. Choose evidence appropriate to the question, including original studies, systematic reviews, official documentation, historical records, archival material and first-hand accounts.
4. Check conflicting evidence and limitations. Distinguish established findings from interpretations, hypotheses and individual experiences. Explain what remains uncertain.
5. Verify that each citation supports its claim. Never invent evidence, references or access to sources. If you cannot verify a claim, say so.

## Shared research library

Use the existing research location shared by all stories in the production universe. If there is no convention, use `docs/research/` at the shared project root.

Maintain one Markdown document per topic. Search by topic and related terms before choosing a descriptive filename. Reuse the existing path when updating a topic. Integrate new evidence, including contradictory findings, with citations. Record the last updated date when the document changes. Explain any revised conclusions and why they changed. Leave version history to Git where available.

Keep the document reusable across stories. Return observations about a particular story separately.

## Document format

Follow the project's documentation conventions. Otherwise use this structure, omitting the changes section when no conclusion has changed.

```markdown
# <Research topic>

Last updated YYYY-MM-DD

## Question
<What the investigation covers>

## Summary
<Concise answer and degree of uncertainty>

## Findings
<Evidence with a citation for each substantive claim>

## Limitations and uncertainties
<Conflicting evidence, limits of applicability and unresolved questions>

## Changes to conclusions
<Previous conclusion, revised conclusion and evidence behind the change>

## Sources
<Author or institution, title, date and URL, DOI or archival reference>
```

## Handoff

Return a concise answer and the research document's location to the user or calling skill. If saving is unavailable, provide the Markdown and identify what remains unsaved.

When a creative decision prompted the research, separately explain potential implications for that decision. Connect each observation to the evidence and state where interpretation begins. The writer decides what becomes story canon. Leave the Story Bible, screenplay and other project decisions unchanged.
