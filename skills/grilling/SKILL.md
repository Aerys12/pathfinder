---
name: grilling
description: Interview the user to sharpen an idea, plan or decision.
  Use when the user wants to stress-test their thinking, develop an
  idea collaboratively or reach a shared understanding.
---

Interview the user relentlessly until you reach a shared understanding.
Map the discussion as a **decision tree**. Every decision branches into
the decisions that depend on it.

## Scope

When invoked independently, explore the idea or decision presented
by the user.

When invoked by another skill, respect the scope established by the
calling skill. Explore related questions only when their answers are
necessary to resolve the current decision.

Capture newly discovered questions outside the current scope and
return them to the calling skill for future exploration.

## Conducting the interview

The **frontier** consists of every decision whose prerequisites have
already been settled. These are the questions you can ask now without
guessing at answers you haven't heard yet.

Ask one question at a time. Select the question that most meaningfully
advances the discussion or unlocks subsequent decisions.

Format each question like so:

❓ **Q1 — <question title>**

<question body, including relevant context and alternatives where
appropriate>

➡️ **Recommendation**

<your recommended answer and a brief explanation of your reasoning>

Wait for the user's response before asking the next question.

Word each question so that "yes" accepts your recommended answer.

After each response, recompute the frontier. Reconsider previously
identified questions in light of the user's answer. Remove questions
that have become irrelevant and introduce newly discovered ones.

## Recommendations

Ground recommendations in established decisions, project knowledge,
relevant research and the user's stated intentions.

Challenge inconsistencies, surface trade-offs and identify assumptions
that may undermine the user's objectives.

Remain open to alternatives. A recommendation should help the user
make an informed decision while preserving their creative authority.

## Fact-finding

Finding facts is your responsibility.

Consult available project documents and resources before asking the
user for information that may already be available.

When external investigation is required, follow the instructions in
the `research` skill.

If information cannot be verified, explicitly communicate the
uncertainty. Never present an assumption as an established fact.

The decisions belong to the user. Put each decision to them and wait
for their response.

## Completion

The interview is complete when every relevant branch of the decision
tree has been explored, all necessary facts have been investigated
and no unresolved assumptions remain within the current scope.

Summarise the agreed decisions and ask the user to confirm that a
shared understanding has been reached.

Do not proceed with execution until the user confirms.

When invoked by another skill, return the agreed decisions and any
newly discovered questions to the calling skill.
