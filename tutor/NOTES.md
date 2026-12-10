# Notes

## What the learner knows

- DP problems and implementations, stated as known "well" (recurrences, table fills, code), including the edit-distance fill (record 0001).
- Hand traceback of an edit-distance table to an optimal alignment, written as a forward edit script (lesson 0001 practice, record 0003; quiz 0001 q3).
- Traceback length is at most n+m (O(n+m)); the moves must be reversed; different tie-breaks give equal-cost alignments (quiz 0001 q2, q4, q5, record 0005).

## What the learner does not know yet

- M1, correction in progress: counts neighbors with equal values as valid moves without adding the move cost (quiz 0001 q1, record 0004). After the hints, the learner gave the right answer to q1 in the chat (2026-12-08) but no reasoning, so the general rule is not yet shown; no record until it is.
- Not yet evidenced: backpointers vs re-deriving as an implementation choice.

## Stated wishes

- Wants to learn traceback for problems like edit distance.
- Asked for a 10-minute lesson to start.

## Working notes

- Objectives: O1 = recover an optimal alignment from a filled edit-distance table by traceback (backpointers or re-deriving), handle ties, know its cost (O(n+m) after an O(nm) fill).
- Misconceptions (ids shared across the workspace): M1 = any minimum-valued neighbor is a valid traceback step (ignores move cost); M2 = moves in traceback order are the forward edit script (forgets to reverse); M3 = the optimal alignment is unique, so differing alignments mean a bug; M4 = traceback costs O(nm) like the fill.
- Lesson 0001 (edit-distance traceback, 10 min) written.
- Lesson 0001 practice (sunday to saturday) checked in the chat 2026-12-08: correct, rated 10/10.
- Quiz 0001 graded 2026-12-08 (submission s1, grades/0001-s1.json): 4/5, q1 wrong with M1. Follow-up set: the learner writes valid_moves(D, i, j, x, y), runs it on the q1 cell and brings back the output.
- MISSION.md written 2026-12-08: implement traceback in an upcoming project (record 0002). Project spec (problems, cost model, language) not yet known; ask for it.
