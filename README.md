# Pathfinder

Pathfinder is an LLM-agnostic planning workflow for animation. It takes a story idea through a completed Story Bible and a scene-by-scene outline. Planning ends when the writer approves both documents. A separate screenwriting workflow uses them to draft, review and revise the screenplay for pre-production.

## How it works

1. **Chart the map.** The writer and assistant agree on the destination, identify open questions and work out which decisions depend on others.
2. **Work through the map.** They tackle one creative decision per session and update the Story Bible as they reach agreement. Research can proceed in parallel.

The map tracks what remains open. The Story Bible records what the writer has established, so a different assistant can pick up the story in a later session.

## Start here

Use [setup-pathfinder](skills/setup-pathfinder/SKILL.md) to configure a writing project in local Markdown or Google Docs. Select the project folder and review the proposed mapping before any changes are made. Existing drafts can keep their names and locations.

The host needs read and write access to the selected workspace. The setup skill supplies instructions for the host and does not install a Drive integration.

Open [Pathfinder](skills/pathfinder/SKILL.md) with the supporting skill folders available. Try one of these requests.

- “Chart the map for my short film about two siblings clearing out their childhood home.”
- “Chart my existing project using the drafts in the configured workspace.”
- “Resume my map and work on the next available ticket.”

The [map format](skills/pathfinder/MAP-FORMAT.md) shows how to track progress across sessions.

See the [design notes](docs/design.md) for the agreed workflow and supporting skills.
