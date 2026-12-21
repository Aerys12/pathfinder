# Issue tracker: GitHub

The map and tickets for this project live as GitHub issues in the project's repository. The story documents (Story Bible, glossary, beat sheet, screenplay, CDRs) live as Markdown files in the same repository, versioned as described in `git.md`. Use the `gh` CLI for all tracker operations. Lifecycle, claims and handoffs follow Pathfinder's shared ticket rules; label strings come from `ticket-labels.md`.

Writers never need to run these commands. The agent runs them and reports results in plain language, naming tickets by title.

## Conventions

- **Create an issue**: `gh issue create --title "..." --body-file -` with a heredoc for the body. The issue number is the ticket's identity; refer to it by title in anything the writer reads.
- **Read an issue**: `gh issue view <number> --json number,title,body,state,stateReason,labels,assignees,comments`.
- **List issues**: `gh issue list --state open --limit 200 --json number,title,labels,assignees` with `--label` filters.
- **Sub-issues**: `gh issue create --parent <map> ...`, or `gh issue edit <map> --add-sub-issue <child>` (`gh` 2.94+). Older `gh`: `gh api --method POST repos/<owner>/<repo>/issues/<map>/sub_issues -F sub_issue_id=<child-db-id>`, where the database id comes from `gh api repos/<owner>/<repo>/issues/<n> --jq .id`. Without sub-issues, put `Part of #<map>` at the top of the child body and add the child to a task list in the map body.
- **Blocking**: GitHub's native issue dependencies. `gh issue create --blocked-by <n>,<n> ...` or `gh issue edit <child> --add-blocked-by <blocker>` (`gh` 2.94+). Older `gh`: `gh api --method POST repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`. Where dependencies aren't available, fall back to a `Blocked by: #<n>, #<n>` line at the top of the child body. Count open blockers with `gh api repos/<owner>/<repo>/issues/<n> --jq .issue_dependencies_summary.blocked_by` (0 means unblocked).
- **Comment**: `gh issue comment <number> --body-file -`. Discussion and dated handoffs are comments; never rewrite earlier comments.
- **Labels**: `gh issue edit <number> --add-label "..."` / `--remove-label "..."`. Setup creates every configured label the repo lacks with `gh label create`.
- **Close**: post the explanation first with `gh issue comment`, then `gh issue close <number> --reason completed` (or `--reason "not planned"`). On an already-closed issue, `gh issue close --comment` drops the comment and still exits 0.
- Infer the repo from `git remote -v`; `gh` does this automatically inside the clone. Before the first `gh issue create` of a session, check the target with `gh repo view --json nameWithOwner`. In a fork, `gh` can default to the upstream parent; confirm with the writer if the target isn't their repo. Never file into `Aerys12/pathfinder` (where these skills come from) unless that is the project.

## Statuses on GitHub

GitHub already tracks most of the lifecycle, so statuses are derived rather than duplicated:

- `open`: open issue, no assignee, no open blocker.
- `blocked`: open issue with at least one open blocker. Add the `blocked` label only when the configured labels say to; the native dependency is authoritative.
- `in-progress`: open issue with an assignee. The assignee is the claim.
- `resolved`: closed as completed, with the answer in a comment.
- `out-of-scope`: closed as not planned, with the `out-of-scope` label and a comment saying why.

Type and participation are labels: `pathfinder:<type>` and `Writer needed` / `Agent can proceed` (or their configured strings).

## Writer identity

Use the GitHub login from `gh api user --jq .login` for assignments, and the Git author name for commits. If the account is shared by several writers, ask each for a distinct preferred name and record it in claim and handoff comments. Never store tokens or credentials in the project.

## When a skill says "publish to the issue tracker"

Create a GitHub issue with the right labels.

## When a skill says "fetch the relevant ticket"

Read it as in **Read an issue** above. The writer will normally give the ticket's title, link or number; search by title with `gh issue list --search "<words> in:title"` when only the title is given.

## Pathfinding operations

Used by `/pathfinder`. The **map** is a single issue with **child** issues as tickets.

- **Map**: one issue labelled `pathfinder:map`, holding the Destination / Notes / Decisions so far / Not yet specified / Out of scope body. In a shared world, title it with the story name so maps are told apart. Edit the body with `gh issue edit <map> --body-file -` after rereading it.
- **Child ticket**: a sub-issue of the map with `## Question` in the body, a `pathfinder:<type>` label and a participation label.
- **Blocking**: see **Blocking** under Conventions. Create tickets first, then wire edges in a second pass with real numbers; flag a cycle or a missing target instead of guessing.
- **Frontier query**: `gh api --paginate repos/{owner}/{repo}/issues/<map>/sub_issues --jq '.[] | select(.state == "open" and (.assignees | length) == 0 and .issue_dependencies_summary.blocked_by == 0) | "#\(.number) \(.title)"'`. Exclude screenplay, episode and production tickets. Order by agreed priority, then map order. Without sub-issues, read the children from the map's task list and drop any with an assignee or an open issue in its `Blocked by` line.
- **Claim**: reread the issue, then `gh issue edit <n> --add-assignee @me` as the session's first write, followed by a comment `Claimed by <writer> at <timestamp with time zone>`. Reread to verify; if someone else is assigned, stop and report.
- **Resolve**: `gh issue comment <n>` with the answer and a dated handoff, `gh issue close <n> --reason completed`, then add a context pointer (gist + link) under the map's `## Decisions so far`. Recheck tickets that depended on it. Commit and push any story documents the resolution changed, and link the commit from the comment.

## Pull requests

Story changes are committed straight to the default branch unless `git.md` says the project uses branches. If it does, open a PR with `gh pr create`, link the ticket with `Closes #<n>` only when merging the PR should resolve it, and let the writer approve the merge.
