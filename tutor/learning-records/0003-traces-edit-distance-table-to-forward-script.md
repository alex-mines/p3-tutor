# Can trace a filled edit-distance table to an optimal alignment in forward order

The learner completed a hand traceback on an unseen table and wrote the resulting edit script in forward order, so the core of O1 (the move rule and reversing the traceback) is in place.
Tie handling and the cost of traceback are not yet evidenced; quiz 0001 covers them.

**Evidence:** lesson 0001 practice (sunday to saturday, distance 3), 2026-12-08: the lesson gave the first three traceback moves and the learner completed the rest, submitting S--UNDAY / SATURDAY with script MIIMSMMM, a valid optimal alignment (two inserts and one substitution) in forward order, with no sign of M2.
