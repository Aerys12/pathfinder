# Issue tracker: GitLab

The map and tickets for this project live as GitLab issues in the project's repository. The story documents live as Markdown files in the same repository, versioned as described in `git.md`. Use the [`glab`](https://gitlab.com/gitlab-org/cli) CLI for all tracker operations. Lifecycle, claims and handoffs follow Pathfinder's shared ticket rules; label strings come from `ticket-labels.md`.

Writers never need to run these commands. The agent runs them and reports results in plain language, naming tickets by title.

## Conventions

- **Create an issue**: `glab issue create --title "..." --description "..."` (heredoc for multi-line). The issue number (IID) is the ticket's identity; refer to it by title in anything the writer reads.
- **Read an issue**: `glab issue view <number> --comments`, or `-F json` for machine-readable output.
- **List issues**: `glab issue list -O json` with `--label` filters.
- **Comment**: `glab issue note <number> --message "..."`. GitLab calls comments "notes". Discussion and dated handoffs are notes; never rewrite earlier ones.
- **Labels**: `glab issue update <number> --label "..."` / `--unlabel "..."`. Setup creates every configured label the project lacks with `glab label create`.
- **Close**: `glab issue close` takes no comment, so post the explanation first with `glab issue note`, then close.
- **Merge requests**: `glab mr create`, `glab mr view`, `glab mr note create`.
- Infer the project from `git remote -v`; `glab` does this automatically inside the clone. Confirm the target with `glab repo view` before the first create of a session.

## Statuses on GitLab

- `open`: open issue, no assignee, no open blocker.
- `blocked`: open issue with an open `blocked_by` link (or an open issue in its `Blocked by` line).
- `in-progress`: open issue with an assignee. The assignee is the claim.
- `resolved`: closed, with the answer in a note.
- `out-of-scope`: closed with the `out-of-scope` label and a note saying why.

Type and participation are labels: `pathfinder:<type>` and `Writer needed` / `Agent can proceed` (or their configured strings). GitLab labels can't contain some characters on older versions; if a label is refused, record the override in `ticket-labels.md`.

## Writer identity

Use the GitLab username from `glab api user --jq .username` (or `glab auth status`) for assignments, and the Git author name for commits. If the account is shared, ask each writer for a distinct preferred name and record it in claim and handoff notes. Never store tokens in the project.

## When a skill says "publish to the issue tracker"

Create a GitLab issue with the right labels.

## When a skill says "fetch the relevant ticket"

Run `glab issue view <number> --comments`. Search by title with `glab issue list --search "<words>"` when only the title is given.

## Pathfinding operations

Used by `/pathfinder`. The **map** is a single issue with **child** issues as tickets.

- **Map**: one issue labelled `pathfinder:map`, holding the Destination / Notes / Decisions so far / Not yet specified / Out of scope body. (On tiers with epics, an epic may hold the map instead; a labelled issue works everywhere.)
- **Child ticket**: an issue with `Part of #<map>` at the top of its description, linked to the map (`glab issue create --linked-issues <map> --link-type relates_to`), `## Question` in the body, a `pathfinder:<type>` label and a participation label.
- **Blocking**: GitLab's native blocking link, added with the `/blocked_by #<n>` quick action as a note (`glab issue note <child> --message "/blocked_by #<blocker>"`). This is a Premium/Ultimate feature; on the free tier fall back to a `Blocked by: #<n>, #<n>` line at the top of the description. Create tickets first, then wire edges in a second pass.
- **Frontier query**: list the map's children with `glab api projects/:id/issues/<map>/links`, keep open issues carrying a `pathfinder:<type>` label, drop any with an assignee or an open blocker. Exclude screenplay, episode and production tickets. Order by agreed priority, then map order.
- **Claim**: reread the issue, `glab issue update <n> --assignee @me` as the session's first write, then a note `Claimed by <writer> at <timestamp with time zone>`. Reread to verify.
- **Resolve**: note the answer and a dated handoff, `glab issue close <n>`, then add a context pointer (gist + link) under the map's `## Decisions so far`. Recheck dependants. Commit and push changed story documents and link the commit from the note.
