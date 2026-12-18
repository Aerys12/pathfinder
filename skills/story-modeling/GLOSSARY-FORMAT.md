# GLOSSARY.md Format

## Structure

```md
# {Story or context name}

{One or two sentences describing this context and why it exists.}

## Language

**Tidekeeper**:
A person entrusted with a **Tide Book**.
_Avoid_: Tide warden, keeper

**Tide Book**:
The official record of crossings entrusted to a **Tidekeeper**.
_Avoid_: Logbook
```

## Rules

- **Be opinionated.** Choose one canonical term and list competing names under `_Avoid_`.
- **Keep definitions tight.** Define the concept in one or two sentences.
- **Bold other glossary terms inside a definition.** Let the surrounding sentence explain the relationship.
- **Include only terms specific to this project.** General writing terms such as protagonist and midpoint belong only if the project gives them a distinct meaning.
- **Group terms under subheadings** when natural clusters emerge. A flat list works for a single cohesive area.

## Single vs multi-context projects

**Single context:** Keep one `GLOSSARY.md` at the project root.

**Multiple contexts:** A root `GLOSSARY-MAP.md` lists the contexts, links to their glossaries and explains how they relate.

```md
# Glossary Map

## Contexts

- [The Crossing](./stories/the-crossing/GLOSSARY.md): the crossing as understood by its keepers
- [The Return](./stories/the-return/GLOSSARY.md): the crossing as understood by returning travellers

## Relationships

- **The Crossing → The Return**: Both stories use the first story's definition of Tidekeeper.
```

If a map exists, follow it to the relevant glossary. If only a root glossary exists, use it. If neither exists, create the root glossary when the first term is resolved. When several contexts exist, infer the relevant one from the discussion and ask only if it remains unclear.
