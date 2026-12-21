# Version control: Git

This project's story documents are Markdown files in a Git repository. The agent handles Git for the writer: writers never need a terminal or Git vocabulary. Describe what happened in plain words ("I saved the new ending to the Story Bible and backed it up"), not commands.

## Settings

- **Remote**: `<origin URL, or "none">`
- **Default branch**: `<main>`
- **Push after saving**: `<yes / no>` _(yes: every commit is pushed so collaborators and other sessions see it.)_
- **Branches**: `<no / yes>` _(no: commit straight to the default branch. yes: one branch per ticket, merged by PR/MR after the writer approves.)_

## Every session

1. **Start**: `git status` and, when a remote exists, `git pull --rebase`. If the working tree has uncommitted changes the agent didn't make, they're the writer's: leave them alone and ask before touching those files.
2. **Save**: after a confirmed change to a story document, ticket file or configuration, stage only the files this session changed (`git add <paths>`, never `git add -A` blind) and commit.
3. **Share**: if **Push after saving** is yes, `git push`. If the push is rejected because someone else pushed, pull with rebase and push again.
4. **End**: report what was committed and whether it was pushed. Never leave a session with confirmed work uncommitted.

## Commit messages

One line, written for the writer, naming the story concept and the ticket by title: `Story Bible: settle Mara's motive (Decide Mara's motive)`. Add a body only to explain why, or to link the ticket.

## Identity

Commits use the writer's Git author name and email (`git config user.name` / `user.email`). If they're unset or shared, ask for the writer's preferred name and email and set them for this repository only (`git config user.name "..."`). Never set global config without asking.

## Safety

- Never force-push, rewrite published history, `reset --hard`, `clean`, or delete branches.
- On a merge or rebase conflict in a story document, stop. Show the writer both versions in plain language and ask which to keep; never pick for them. The conflict is a creative decision, not a technical one.
- Retired documents (such as a superseded CDR) are deleted and kept in Git history. Mention the commit so the writer can find the old version.
- Never commit credentials, tokens, `.env` files or large media renders. Keep renders and generated video out of Git unless the project uses Git LFS; record their locations in the ticket instead.
