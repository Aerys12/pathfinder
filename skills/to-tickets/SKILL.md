---
name: to-tickets
description: Turn confirmed pre-production breakdowns or approved story material into reviewable writing tickets with acceptance criteria and dependencies. Use when Pathfinder or the writer requests a work breakdown or publication of an approved plan.
disable-model-invocation: true
---

# To tickets

Translate established creative decisions into work a writer can evaluate. Pathfinder owns discovery and the map. This skill plans and publishes tickets. It leaves drafting, claiming and resolving them to subsequent sessions.

## 1. Establish what is ready

Read the project configuration, relevant map entries and existing tickets. Follow the project’s story document rules. Use the supplied plan, conversation or linked source, including relevant comments and approvals. Check the Story Bible, applicable universe rules, Creative Decision Records and latest approved material for this scope.

Preserve the writer’s terminology. Identify existing work before proposing additions. Return unresolved creative choices to Pathfinder as questions. Never turn an unapproved idea into an acceptance criterion. If no workspace is configured, a draft is still possible. Use [setup-pathfinder](../setup-pathfinder/SKILL.md) before publication.

## 2. Draft complete units of work

Choose the smallest outcome that can be completed in one working session and reviewed on its own. Split oversized work at a meaningful narrative boundary. Keep connected action, dialogue and character choices together.

- After narrative review, use a `scene-outline` ticket for the preliminary episode or sequence breakdown. If boundaries are still unknown, stop the breakdown there.
- Once that breakdown is approved, propose one `scene-outline` ticket per episode or standalone film sequence. Each delivers connected scenes with settings, participants, goals, obstacles and changes. For episode tickets, include the runtime target (or mark it open), a timing estimate for the dramatic moments, the estimated total and any boundary decision for the writer. Apply the same criterion to a standalone sequence with a duration target.
- Only when the writer or downstream writing workflow requests implementation after approval of both the Story Bible and Scene Outline, use `screenplay` for a complete draft of the corresponding episode or sequence. Require its approved outline before drafting. Include continuity dependencies only when work genuinely depends on another section.
- For accepted review findings, use `revision`. Group fixes that share a cause, retain links to the findings and identify the originating work. Follow the required re-review process.

For pre-production require confirmed scope and completed discovery. Use `pre-production` for preparation tasks, `review` for readiness and `revision` for accepted changes. Link each task to a current scene and specialist. Reuse existing assignments. Exclude future work, rejected sources and speculative replacements. Return links to the preparation document outside the planning map. Keep existing statuses.

## 3. Check dependencies and obtain approval

For each proposed blocker, ask whether the deliverable can be completed and assessed without it. Remove ordering preferences masquerading as prerequisites. Check for missing references, cycles and duplicate work. Preserve existing approvals and collaborator claims.

Present a numbered list with each title, type, deliverable, acceptance criteria and blockers by name. Describe what can start immediately. Invite the writer to correct the scope, splits or dependencies. Ask one question at a time. Revise until the writer confirms the breakdown. A request to draft alone does not authorize publication.

## 4. Publish the approved breakdown

Follow the [shared rules](../setup-pathfinder/ticket-rules.md) and the configured [local Markdown](../setup-pathfinder/issue-tracker-local.md) or [Google Docs](../setup-pathfinder/issue-tracker-google-docs.md) procedure.

Recheck the tracker for concurrent changes. Reuse matching tickets and report conflicts. Create one document per new ticket in dependency order, blockers first. Use actual links once targets exist. Keep unverified entries blocked until dependencies are checked.

### Ticket template

```markdown
# <Descriptive title>

**Type** <configured type>  
**Participation** <Writer needed or Agent can proceed>\
**Source** <named link to approved material or parent>  
**Deliverable** <independently reviewable result>  
**Blocked by** <linked prerequisite titles or None>  
**Status** <open or blocked>  
**Assignee and claim time** <unassigned until claimed>

## Acceptance criteria

- [ ] <Observable outcome grounded in an approved decision>
- [ ] <How the writer can verify the result>

## Discussion and handoffs

## Resolution and supporting links

```

### Verify and return

Verify each new ticket’s links, status and acceptance criteria. Return planning ticket links, available work and blockers to Pathfinder for map indexing. Return screenplay tickets to the separate writing workflow. For standalone requests, return results to the writer. Leave the parent ticket unchanged. If publication is interrupted, report saved and pending work and check existing tickets before retrying.
