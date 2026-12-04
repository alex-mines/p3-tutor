# Dynamic programming saves work by reusing answers to subproblems

John can explain what dynamic programming is: a way to solve a problem from the answers to its subproblems, so that work a naive recursive solution would repeat is done only once.
He knows DP can be used only on problems with certain properties, not on every problem.

He can describe its two approaches at a high level.
Top-down DP starts from the original problem and recurses, checking a cache before each computation so that each subproblem is only computed once.
Bottom-up DP fills a table starting from the base cases, so that the answer to the original problem ends up in one of its cells.

**Evidence:** Explained, in his own words, why a naive recursive solution is slow on a problem like Fibonacci: the same subproblems are calculated repeatedly.

**Implications:** How each approach orders its computation came up only briefly, and he tends to think of top-down as computing the top answer first and to assume tables are always filled row by row.
He has not yet implemented a naive, top-down or bottom-up solution himself, or turned a problem statement into a recurrence.
