---
name: handoff
description: Compact the current story session into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save it to the temporary directory of the user's OS, not the project's folder or Drive. If you can't write files, return it instead as one plain-text code block the writer can paste into a new chat.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (the map, tickets, Story Bible, beat sheet, Creative Decision Records, drafts, reviews). Reference them by path or link instead. Never write the handoff into the map or a ticket: progress lives in tickets.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.
