# Knows traceback's path-length bound, the reversal, and that tie-breaks give equal-cost alignments

The learner bounded traceback length by n+m with the correct reason (each move lowers i, j or both), reversed the recorded moves into a forward script, and knows that different tie-breaks give different alignments of equal cost.
This covers the cost and tie-equivalence parts of O1 that record 0003 left open.

**Evidence:** quiz 0001, submission s1, graded 2026-12-08: q2 correct with the stated reason (7 deletions plus 4 insertions), q3 correct (traced an unseen table to the forward script), q4 correct (no M2), q5 correct (no M3).
