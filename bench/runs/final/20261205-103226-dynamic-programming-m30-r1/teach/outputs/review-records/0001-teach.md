# Review record: lesson 0001-from-recurrence-to-code (O2, 30 min)

## Word budget
Plan total: 4,500 words. Section writers' reported words against budget: 01 164/150 (warm-up only), 02 314/400, 03 357/500, 04 502/600, 05 450/450, 06 539/600, 07 426/450, 08 560/600, 09 409/400, 10 227/250. Assembled draft: about 3,958 words (26.4 min by the reviewer's count), short of the 4,500 plan but inside the bench's 2,700-6,750 range. Edits after review cut a few more words.

## Facts reviewer
- Dartmouth attributions (reachable subproblems; table fill) could not be verified from the PDF text: kept, since the search snippet reported them; noted as unverified.
- Erickson attributions for exponential calls, work = subproblems x per-call work: kept (matches the search snippet and standard notes). The "dependency order" attribution was the lesson's own inference: attribution removed.
- Table C said rows must run last to first: reworded to cover column-by-column filling too.
- `paths_memo(1,3)` in the optional extension had the wrong signature: fixed.
- Optional note on big-integer addition cost: not added (out of scope).

## Alignment reviewer
- 2D memo step was a big jump: added a sentence that the key is now the pair (r,c).
- Work-count comparison in the grid example and the W(n) comparison served a later objective: cut to a sentence or removed.
- Practice used a different `paths_table` signature from the worked example: matched to (R, C, closed).
- Warm-up promised a Fibonacci exercise that did not exist: reworded.
- Stacked analogies: dishes analogy cut.
- Not changed: abstract T(i,j) section kept because it targets the "tables are filled row by row" misconception from NOTES.md; stair/Fibonacci double example kept as the overview's bridge from the learner's examples.

## Pedagogy reviewer
- Answer positions (2, 2, 3): moved to 1, 4, 3.
- Overview check gave itself away by echoing the stem's words: rewritten to describe top-down without the cue words, with a tempting distractor.
- Memoization, tabulation, memo, memo key and fill order defined at or before first use.

## Quality reviewer
- Reading time 26.4 min, inside range. Labels summed to 30.
- Practice was labeled 3 min but needs more working time: relabeled 5 min, Overview and the row-by-row misconception section cut to 2 min each; labels still total 30.
- Not changed: splitting the practice task, since the objective needs all three versions.

## Process note
The shell refused to run the assembly script, so the draft and the final lesson were written with the Write tool.
