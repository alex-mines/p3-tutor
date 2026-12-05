# Notes

## What John knows
- Python and C++ from earlier courses, including OOP, recursion and big-O time complexity.
- Recurrence math, but only in a math setting, never to describe an algorithm.
- What DP is, top-down versus bottom-up at a high level, and that DP needs certain properties to apply (learning record 0001).

## What John does not know yet
- Has not implemented a naive, top-down or bottom-up solution himself; for example, he has never written a memo cache or filled a table in code.
- Has not turned a problem statement into a recurrence, meaning choosing the subproblem's inputs, the base cases and the recurrence.
- Tends to think of top-down as computing the top answer first.
- Assumes tables are always filled row by row.
- In chat he asked how much faster top-down is, "since it computes each subproblem many times, just faster". This conflicts with his earlier correct explanation (record 0001): memoization computes each distinct subproblem once. The tutor corrected it with Fibonacci call counts (exponential versus linear); it is not yet confirmed that the correction landed.

## Working notes
- Quiz 0001 (what DP is) was taken once, `submissions/s1.json`, right after the first session.
  It has not been graded yet.
- Next in the mission is implementing the naive, top-down and bottom-up versions of a known recurrence such as Fibonacci, then writing recurrences of his own, because the first exam is in three weeks and may ask for pseudocode or ask questions about given pseudocode.
