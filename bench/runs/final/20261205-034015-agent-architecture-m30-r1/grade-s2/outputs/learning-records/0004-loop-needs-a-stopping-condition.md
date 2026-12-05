# Open misconception: a looping agent will eventually succeed without a limit (M6)

Riley chose to leave a stalled agent running, expecting it to fix the bug eventually, so Riley does not yet see that the agent program must enforce a stopping condition such as a step limit.
This matters for the budget: an unbounded loop spends model usage without progress.

**Evidence:** quiz 0001, submission s2, item q3 (wrong, M6).

**Implications:** Teach stopping conditions and cost together, and re-check with a fresh scenario before treating M6 as corrected.
