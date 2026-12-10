# Misconception M1: treats neighbors with equal values as valid moves without adding the move cost

At a cell whose neighbors all hold the cell's value, the learner counted every neighbor as a valid traceback step, ignoring that a move is valid only when neighbor plus move cost equals the cell. This is not yet corrected, and in an implementation it produces invalid alignments, so the next session should address it first.

**Evidence:** quiz 0001, submission s1, item q1 (wrong, M1), graded 2026-12-08; the feedback gave hints only.

**Implications:** check the correction through the follow-up the grade set: a valid_moves(D, i, j, x, y) function run on the q1 cell. Retest it later on a fresh cell where equal neighbor values hide moves of different costs.
